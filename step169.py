from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn

app = FastAPI(title="Step 169 - Docker Intro Server")


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <title>169단계 - Docker 입문</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 40px auto;
                line-height: 1.6;
            }
            .box {
                border: 1px solid #ddd;
                border-radius: 12px;
                padding: 24px;
            }
            h1 {
                margin-top: 0;
            }
            code {
                background: #f4f4f4;
                padding: 2px 6px;
                border-radius: 6px;
            }
        </style>
    </head>
    <body>
        <div class="box">
            <h1>169단계 - Docker 입문</h1>
            <p>이 서버는 다음 단계에서 Docker 컨테이너 안에 담길 Python 웹 서버입니다.</p>
            <p>현재 상태: <strong>정상 실행 중</strong></p>
            <hr>
            <p>상태 확인 API: <code>/health</code></p>
            <p>설명 API: <code>/info</code></p>
        </div>
    </body>
    </html>
    """


@app.get("/health")
def health():
    return {
        "status": "ok",
        "step": 169,
        "message": "Docker에 담기 전 Python 서버가 정상 동작 중입니다."
    }


@app.get("/info")
def info():
    return {
        "stage": "169단계",
        "topic": "Docker 입문",
        "description": "Python 서버를 컨테이너에 담기 전에 서버 단독 실행을 먼저 검증하는 단계",
        "next_step": "170단계 - Dockerfile 작성"
    }


if __name__ == "__main__":
    uvicorn.run("step169:app", host="127.0.0.1", port=8000, reload=True)