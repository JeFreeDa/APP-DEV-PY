from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from dotenv import load_dotenv
from pathlib import Path
import requests
import os

# step159.py 위치 기준 .env 절대경로
BASE_DIR = Path(__file__).resolve().parent
ENV_FILE = BASE_DIR / ".env"

# .env 로드
load_dotenv(ENV_FILE)

app = FastAPI()

AI_API_KEY = os.getenv("OPENAI_API_KEY")

# 디버그 확인
print("ENV FILE:", ENV_FILE)
print("API KEY LOADED:", AI_API_KEY is not None)


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <title>159단계 - AI API 연동</title>
        <style>
            body { font-family: Arial; max-width: 800px; margin: 40px auto; }
            textarea { width: 100%; height: 120px; }
            button { margin-top: 10px; padding: 10px 18px; }
            #result {
                margin-top: 20px;
                padding: 15px;
                border: 1px solid #ccc;
                border-radius: 8px;
                white-space: pre-wrap;
            }
        </style>
    </head>
    <body>
        <h1>159단계 - AI API 연동</h1>

        <textarea id="prompt" placeholder="질문 입력"></textarea>
        <br>
        <button onclick="askAI()">AI 질문</button>

        <div id="result">대기 중</div>

        <script>
            async function askAI(){
                const prompt = document.getElementById("prompt").value;

                const res = await fetch("/ask", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({prompt})
                });

                const data = await res.json();
                document.getElementById("result").innerText = data.answer;
            }
        </script>
    </body>
    </html>
    """


@app.post("/ask")
def ask_ai(payload: dict):

    if not AI_API_KEY:
        return {"answer": "OPENAI_API_KEY (.env) 가 없습니다."}

    prompt = payload.get("prompt", "")

    response = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {AI_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "gpt-4.1-mini",
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }
    )

    if response.status_code != 200:
        return JSONResponse(
            status_code=500,
            content={"answer": response.text}
        )

    data = response.json()
    answer = data["choices"][0]["message"]["content"]

    return {"answer": answer}