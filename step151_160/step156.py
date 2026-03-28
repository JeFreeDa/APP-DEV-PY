from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from threading import Lock

app = FastAPI()

# 공유 자원
click_count = 0

# 동시 접근 보호용 락
count_lock = Lock()


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <title>156단계 - 동시성 문제 해결</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 700px;
                margin: 40px auto;
                line-height: 1.6;
            }
            h1 {
                margin-bottom: 8px;
            }
            .box {
                border: 1px solid #ccc;
                border-radius: 10px;
                padding: 20px;
                margin-top: 20px;
            }
            button {
                padding: 12px 20px;
                font-size: 16px;
                cursor: pointer;
            }
            #count {
                font-size: 28px;
                font-weight: bold;
                margin: 15px 0;
            }
            .desc {
                color: #555;
                margin-top: 10px;
            }
        </style>
    </head>
    <body>
        <h1>156단계 - 동시성 문제 해결</h1>
        <p>여러 명이 동시에 클릭해도 count 값이 꼬이지 않도록 서버에서 Lock으로 보호합니다.</p>

        <div class="box">
            <div>현재 클릭 수</div>
            <div id="count">0</div>
            <button onclick="increaseCount()">클릭 +1</button>
            <button onclick="loadCount()">새로고침 없이 현재 값 확인</button>
            <div class="desc">
                여러 브라우저 창에서 동시에 눌러도 서버가 안전하게 증가 처리합니다.
            </div>
        </div>

        <script>
            async function loadCount() {
                const response = await fetch("/count");
                const data = await response.json();
                document.getElementById("count").innerText = data.count;
            }

            async function increaseCount() {
                const response = await fetch("/click", {
                    method: "POST"
                });
                const data = await response.json();
                document.getElementById("count").innerText = data.count;
            }

            loadCount();
        </script>
    </body>
    </html>
    """


@app.get("/count")
def get_count():
    global click_count
    return {"count": click_count}


@app.post("/click")
def click():
    global click_count

    with count_lock:
        click_count += 1
        new_count = click_count

    return {"count": new_count}