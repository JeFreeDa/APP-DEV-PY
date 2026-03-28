import os
from uuid import uuid4

from fastapi import FastAPI, File, UploadFile
from fastapi.staticfiles import StaticFiles


app = FastAPI(title="121단계 - 다중 파일 업로드")


# =========================
# 업로드 폴더 준비
# =========================
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# =========================
# 정적 파일 경로 연결
# =========================
app.mount("/files", StaticFiles(directory=UPLOAD_DIR), name="files")


@app.get("/")
def home():
    return {
        "message": "121단계 - 다중 파일 업로드",
        "upload_api": "POST /upload-many",
        "file_url_example": "/files/저장된파일명"
    }


# =========================
# 다중 파일 업로드
# =========================
@app.post("/upload-many")
async def upload_many_files(files: list[UploadFile] = File(...)):
    uploaded_results = []

    for uploaded_file in files:
        original_filename = uploaded_file.filename or "no_name"
        file_extension = ""

        if "." in original_filename:
            file_extension = original_filename.rsplit(".", 1)[1]

        if file_extension:
            saved_filename = f"{uuid4()}.{file_extension}"
        else:
            saved_filename = str(uuid4())

        file_path = os.path.join(UPLOAD_DIR, saved_filename)

        file_bytes = await uploaded_file.read()

        with open(file_path, "wb") as buffer:
            buffer.write(file_bytes)

        uploaded_results.append(
            {
                "original_filename": original_filename,
                "saved_filename": saved_filename,
                "content_type": uploaded_file.content_type,
                "size": len(file_bytes),
                "url": f"/files/{saved_filename}",
            }
        )

    return {
        "count": len(uploaded_results),
        "files": uploaded_results,
    }