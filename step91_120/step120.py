import os
from uuid import uuid4

from fastapi import FastAPI, File, UploadFile
from fastapi.staticfiles import StaticFiles


app = FastAPI(title="120단계 - 파일 서버 독립 운영")


# =========================
# 업로드 폴더 생성
# =========================
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# =========================
# 정적 파일 서버 연결
# =========================
app.mount("/files", StaticFiles(directory=UPLOAD_DIR), name="files")


@app.get("/")
def home():
    return {
        "message": "120단계 파일 서버",
        "upload": "POST /upload",
        "example": "/files/파일명"
    }


# =========================
# 파일 업로드 API
# =========================
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_extension = file.filename.split(".")[-1]
    saved_filename = f"{uuid4()}.{file_extension}"

    file_path = os.path.join(UPLOAD_DIR, saved_filename)

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    return {
        "filename": saved_filename,
        "url": f"/files/{saved_filename}"
    }