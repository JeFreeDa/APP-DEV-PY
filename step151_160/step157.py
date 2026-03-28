from pathlib import Path
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import HTMLResponse, JSONResponse

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
TEMP_DIR = BASE_DIR / "chunk_temp"
UPLOAD_DIR = BASE_DIR / "uploads"

TEMP_DIR.mkdir(exist_ok=True)
UPLOAD_DIR.mkdir(exist_ok=True)


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <title>157단계 - 청크 업로드</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 760px;
                margin: 40px auto;
                line-height: 1.6;
            }
            .box {
                border: 1px solid #ccc;
                border-radius: 10px;
                padding: 20px;
                margin-top: 20px;
            }
            button {
                padding: 10px 18px;
                cursor: pointer;
            }
            #status {
                margin-top: 15px;
                white-space: pre-line;
            }
            progress {
                width: 100%;
                height: 28px;
                margin-top: 15px;
            }
        </style>
    </head>
    <body>
        <h1>157단계 - 대용량 파일 청크 업로드</h1>
        <p>파일을 잘게 나눠 서버로 보내고, 서버가 다시 합쳐 저장합니다.</p>

        <div class="box">
            <input type="file" id="fileInput">
            <button onclick="uploadFileInChunks()">업로드 시작</button>
            <progress id="progressBar" value="0" max="100"></progress>
            <div id="status">대기 중</div>
        </div>

        <script>
            async function uploadFileInChunks() {
                const fileInputElement = document.getElementById("fileInput");
                const statusElement = document.getElementById("status");
                const progressBarElement = document.getElementById("progressBar");

                const selectedFile = fileInputElement.files[0];

                if (!selectedFile) {
                    statusElement.innerText = "파일을 먼저 선택하세요.";
                    return;
                }

                const chunkSize = 1024 * 1024;
                const totalChunks = Math.ceil(selectedFile.size / chunkSize);

                statusElement.innerText = "업로드 시작...";
                progressBarElement.value = 0;

                for (let chunkIndex = 0; chunkIndex < totalChunks; chunkIndex++) {
                    const startByte = chunkIndex * chunkSize;
                    const endByte = Math.min(startByte + chunkSize, selectedFile.size);
                    const fileChunk = selectedFile.slice(startByte, endByte);

                    const formData = new FormData();
                    formData.append("file", fileChunk, selectedFile.name);
                    formData.append("file_name", selectedFile.name);
                    formData.append("chunk_index", chunkIndex);
                    formData.append("total_chunks", totalChunks);

                    const response = await fetch("/upload-chunk", {
                        method: "POST",
                        body: formData
                    });

                    const result = await response.json();

                    if (!response.ok) {
                        statusElement.innerText = "업로드 실패: " + result.detail;
                        return;
                    }

                    const percent = Math.floor(((chunkIndex + 1) / totalChunks) * 100);
                    progressBarElement.value = percent;
                    statusElement.innerText = `${chunkIndex + 1} / ${totalChunks} 청크 업로드 완료`;
                }

                const mergeResponse = await fetch("/merge-chunks", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        file_name: selectedFile.name,
                        total_chunks: totalChunks
                    })
                });

                const mergeResult = await mergeResponse.json();

                if (!mergeResponse.ok) {
                    statusElement.innerText = "병합 실패: " + mergeResult.detail;
                    return;
                }

                progressBarElement.value = 100;
                statusElement.innerText =
                    "업로드 완료\\n저장 파일: " + mergeResult.saved_file;
            }
        </script>
    </body>
    </html>
    """


@app.post("/upload-chunk")
async def upload_chunk(
    file: UploadFile = File(...),
    file_name: str = Form(...),
    chunk_index: int = Form(...),
    total_chunks: int = Form(...)
):
    safe_file_name = Path(file_name).name
    temp_folder = TEMP_DIR / safe_file_name
    temp_folder.mkdir(exist_ok=True)

    chunk_path = temp_folder / f"{chunk_index}.part"

    content = await file.read()
    with open(chunk_path, "wb") as target_file:
        target_file.write(content)

    return JSONResponse({
        "message": "chunk uploaded",
        "chunk_index": chunk_index,
        "total_chunks": total_chunks
    })


@app.post("/merge-chunks")
async def merge_chunks(payload: dict):
    file_name = payload.get("file_name")
    total_chunks = payload.get("total_chunks")

    if not file_name or total_chunks is None:
        return JSONResponse(
            status_code=400,
            content={"detail": "file_name 또는 total_chunks가 없습니다."}
        )

    safe_file_name = Path(file_name).name
    temp_folder = TEMP_DIR / safe_file_name
    final_path = UPLOAD_DIR / safe_file_name

    if not temp_folder.exists():
        return JSONResponse(
            status_code=400,
            content={"detail": "임시 청크 폴더가 없습니다."}
        )

    with open(final_path, "wb") as merged_file:
        for chunk_index in range(total_chunks):
            chunk_path = temp_folder / f"{chunk_index}.part"

            if not chunk_path.exists():
                return JSONResponse(
                    status_code=400,
                    content={"detail": f"{chunk_index}번 청크가 없습니다."}
                )

            with open(chunk_path, "rb") as part_file:
                merged_file.write(part_file.read())

    for chunk_index in range(total_chunks):
        chunk_path = temp_folder / f"{chunk_index}.part"
        if chunk_path.exists():
            chunk_path.unlink()

    if temp_folder.exists():
        temp_folder.rmdir()

    return {
        "message": "merge complete",
        "saved_file": str(final_path.name)
    }