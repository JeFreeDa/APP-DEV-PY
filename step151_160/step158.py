from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent
VIDEO_DIR = BASE_DIR / "videos"
VIDEO_DIR.mkdir(exist_ok=True)

VIDEO_FILE = VIDEO_DIR / "sample.mp4"


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <title>158단계 - 비디오 스트리밍</title>
        <style>
            body {
                font-family: Arial;
                max-width: 800px;
                margin: 40px auto;
            }
            video {
                width: 100%;
                border: 1px solid #ccc;
                border-radius: 10px;
            }
        </style>
    </head>
    <body>
        <h1>158단계 - 비디오 스트리밍 프로토타입</h1>
        <video controls>
            <source src="/video" type="video/mp4">
        </video>
    </body>
    </html>
    """


@app.get("/video")
def stream_video(request: Request):

    file_size = VIDEO_FILE.stat().st_size
    range_header = request.headers.get("range")

    start = 0
    end = file_size - 1

    if range_header:
        range_value = range_header.replace("bytes=", "")
        start_str, end_str = range_value.split("-")
        start = int(start_str)
        if end_str:
            end = int(end_str)

    chunk_size = 1024 * 1024

    def iter_file():
        with open(VIDEO_FILE, "rb") as video:
            video.seek(start)
            remaining = end - start + 1

            while remaining > 0:
                read_size = min(chunk_size, remaining)
                data = video.read(read_size)
                if not data:
                    break
                yield data
                remaining -= len(data)

    headers = {
        "Content-Range": f"bytes {start}-{end}/{file_size}",
        "Accept-Ranges": "bytes",
        "Content-Length": str(end - start + 1),
        "Content-Type": "video/mp4",
    }

    return StreamingResponse(
        iter_file(),
        status_code=206,
        headers=headers
    )