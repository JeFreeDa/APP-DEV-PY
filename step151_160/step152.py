from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
import uvicorn

app = FastAPI()

html_content = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>152단계 - 실시간 채팅 서비스</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 40px;
            background-color: #f7f7f7;
        }

        .chatWrap {
            max-width: 720px;
            margin: 0 auto;
            background: white;
            border: 1px solid #ddd;
            border-radius: 12px;
            padding: 20px;
        }

        h1 {
            margin-top: 0;
        }

        #chatBox {
            height: 360px;
            border: 1px solid #ccc;
            border-radius: 8px;
            padding: 12px;
            overflow-y: auto;
            background: #fafafa;
            margin-bottom: 12px;
        }

        .chatLine {
            margin: 8px 0;
            padding: 8px 10px;
            border-radius: 8px;
            background: #eeeeee;
        }

        .myLine {
            background: #dbeafe;
        }

        .serverLine {
            background: #e8f5e9;
        }

        .systemLine {
            background: #fff3cd;
        }

        .inputRow {
            display: flex;
            gap: 8px;
        }

        #messageInput {
            flex: 1;
            padding: 10px;
            border: 1px solid #bbb;
            border-radius: 8px;
        }

        button {
            padding: 10px 16px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
        }
    </style>
</head>
<body>
    <div class="chatWrap">
        <h1>152단계 - 실시간 채팅 서비스</h1>
        <p>WebSocket으로 실시간 채팅 구조를 확인합니다.</p>

        <div id="chatBox"></div>

        <div class="inputRow">
            <input id="messageInput" type="text" placeholder="메시지를 입력하세요">
            <button onclick="sendMessage()">전송</button>
        </div>
    </div>

    <script>
        const socketClient = new WebSocket("ws://127.0.0.1:8000/ws");
        const chatBox = document.getElementById("chatBox");
        const messageInput = document.getElementById("messageInput");

        socketClient.onopen = function () {
            appendMessage("systemLine", "시스템", "채팅 서버에 연결되었습니다.");
        };

        socketClient.onmessage = function (event) {
            appendMessage("serverLine", "서버", event.data);
        };

        socketClient.onclose = function () {
            appendMessage("systemLine", "시스템", "채팅 연결이 종료되었습니다.");
        };

        function sendMessage() {
            const messageValue = messageInput.value.trim();

            if (messageValue === "") {
                return;
            }

            socketClient.send(messageValue);
            appendMessage("myLine", "나", messageValue);
            messageInput.value = "";
            messageInput.focus();
        }

        function appendMessage(classNameValue, senderValue, messageValue) {
            const lineElement = document.createElement("div");
            lineElement.className = "chatLine " + classNameValue;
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
async def chat_socket(websocket: WebSocket):
    await websocket.accept()
    await websocket.send_text("환영합니다. 메시지를 보내보세요.")

    try:
        while True:
            client_message = await websocket.receive_text()
            reply_message = f"실시간 응답 완료 → {client_message}"
            await websocket.send_text(reply_message)
    except WebSocketDisconnect:
        print("클라이언트 연결 종료")


if __name__ == "__main__":
    uvicorn.run("step152:app", host="127.0.0.1", port=8000, reload=True)