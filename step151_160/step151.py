from fastapi import FastAPI, WebSocket
from fastapi.responses import HTMLResponse
import uvicorn

app = FastAPI()

html_content = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>151단계 - WebSocket 기초</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 40px;
        }
        h1 {
            margin-bottom: 10px;
        }
        #chatBox {
            width: 100%;
            max-width: 700px;
            height: 300px;
            border: 1px solid #ccc;
            padding: 12px;
            overflow-y: auto;
            margin-bottom: 12px;
            background: #fafafa;
        }
        #messageInput {
            width: 420px;
            padding: 10px;
        }
        button {
            padding: 10px 14px;
            cursor: pointer;
        }
        .line {
            margin: 6px 0;
        }
    </style>
</head>
<body>
    <h1>151단계 - WebSocket 기초</h1>
    <p>브라우저와 Python 서버가 실시간으로 메시지를 주고받습니다.</p>

    <div id="chatBox"></div>

    <input id="messageInput" type="text" placeholder="메시지를 입력하세요">
    <button onclick="sendMessage()">보내기</button>

    <script>
        const socketClient = new WebSocket("ws://127.0.0.1:8000/ws");
        const chatBox = document.getElementById("chatBox");
        const messageInput = document.getElementById("messageInput");

        socketClient.onopen = function () {
            appendLine("시스템", "WebSocket 연결 성공");
        };

        socketClient.onmessage = function (event) {
            appendLine("서버", event.data);
        };

        socketClient.onclose = function () {
            appendLine("시스템", "연결 종료");
        };

        function sendMessage() {
            const messageValue = messageInput.value.trim();

            if (messageValue === "") {
                return;
            }

            socketClient.send(messageValue);
            appendLine("나", messageValue);
            messageInput.value = "";
            messageInput.focus();
        }

        function appendLine(senderValue, messageValue) {
            const lineElement = document.createElement("div");
            lineElement.className = "line";
            lineElement.textContent = senderValue + ": " + messageValue;
            chatBox.appendChild(lineElement);
            chatBox.scrollTop = chatBox.scrollHeight;
        }

        messageInput.addEventListener("keydown", function (event) {
            if (event.key === "Enter") {
                sendMessage();
            }
        });
    </script>
</body>
</html>
"""

@app.get("/")
def home():
    return HTMLResponse(html_content)


@app.websocket("/ws")
async def websocket_chat(websocket: WebSocket):
    await websocket.accept()

    while True:
        client_message = await websocket.receive_text()
        server_message = f"서버가 받은 메시지: {client_message}"
        await websocket.send_text(server_message)


if __name__ == "__main__":
    uvicorn.run("step151:app", host="127.0.0.1", port=8000, reload=True)