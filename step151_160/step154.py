from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
import uvicorn
import asyncio
from datetime import datetime

app = FastAPI()

html_content = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>154단계 - 실시간 알림</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 40px;
            background-color: #f4f6f8;
        }

        .pageWrap {
            max-width: 900px;
            margin: 0 auto;
            background: white;
            padding: 24px;
            border-radius: 14px;
            border: 1px solid #ddd;
        }

        h1 {
            margin-top: 0;
        }

        .statusBox {
            padding: 12px;
            margin-bottom: 14px;
            border-radius: 10px;
            background: #eef6ff;
            border: 1px solid #cfe2ff;
        }

        #logBox {
            height: 360px;
            overflow-y: auto;
            border: 1px solid #ccc;
            background: #fafafa;
            border-radius: 10px;
            padding: 12px;
        }

        .logLine {
            margin: 6px 0;
            padding: 8px 10px;
            border-radius: 8px;
            background: #eeeeee;
        }

        .systemLine {
            background: #fff3cd;
        }

        .serverLine {
            background: #e8f5e9;
        }

        .clientLine {
            background: #dbeafe;
        }

        button {
            padding: 10px 16px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            margin-top: 12px;
        }
    </style>
</head>
<body>
    <div class="pageWrap">
        <h1>154단계 - 실시간 알림</h1>
        <p>서버가 먼저 알림을 보내는 구조를 확인합니다.</p>

        <div class="statusBox" id="statusText">상태: 연결 대기</div>

        <div id="logBox"></div>

        <button onclick="sendPing()">서버에 Ping 보내기</button>
    </div>

    <script>
        const socketClient = new WebSocket("ws://127.0.0.1:8000/ws");
        const statusText = document.getElementById("statusText");
        const logBox = document.getElementById("logBox");

        socketClient.onopen = function () {
            statusText.textContent = "상태: 서버 연결 완료";
            appendLog("systemLine", "시스템", "WebSocket 연결 성공");
        };

        socketClient.onmessage = function (event) {
            appendLog("serverLine", "서버", event.data);
        };

        socketClient.onclose = function () {
            statusText.textContent = "상태: 연결 종료";
            appendLog("systemLine", "시스템", "WebSocket 연결 종료");
        };

        function sendPing() {
            socketClient.send("ping");
            appendLog("clientLine", "클라이언트", "ping 전송");
        }

        function appendLog(classNameValue, senderValue, messageValue) {
            const lineElement = document.createElement("div");
            lineElement.className = "logLine " + classNameValue;
            lineElement.textContent = senderValue + ": " + messageValue;
            logBox.appendChild(lineElement);
            logBox.scrollTop = logBox.scrollHeight;
        }
    </script>
</body>
</html>
"""

@app.get("/")
def home():
    return HTMLResponse(html_content)


@app.websocket("/ws")
async def websocket_notification(websocket: WebSocket):
    await websocket.accept()
    await websocket.send_text("알림 서버 연결 완료")

    async def push_notifications():
        while True:
            now_text = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            await websocket.send_text(f"서버 알림 도착 → 현재 시각: {now_text}")
            await asyncio.sleep(3)

    notification_task = asyncio.create_task(push_notifications())

    try:
        while True:
            client_message = await websocket.receive_text()
            await websocket.send_text(f"클라이언트 메시지 수신 → {client_message}")
    except WebSocketDisconnect:
        print("클라이언트 연결 종료")
    finally:
        notification_task.cancel()


if __name__ == "__main__":
    uvicorn.run("step154:app", host="127.0.0.1", port=8000, reload=True)