from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
import uvicorn
import json

app = FastAPI()

html_content = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>153단계 - SafePath 실시간 관제</title>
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

        .controlRow {
            margin-bottom: 14px;
        }

        button {
            padding: 10px 16px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            margin-right: 8px;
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

        .clientLine {
            background: #dbeafe;
        }

        .serverLine {
            background: #e8f5e9;
        }

        .systemLine {
            background: #fff3cd;
        }
    </style>
</head>
<body>
    <div class="pageWrap">
        <h1>153단계 - SafePath 실시간 관제</h1>
        <p>가상의 위치 데이터를 WebSocket으로 서버에 계속 전송합니다.</p>

        <div class="statusBox" id="statusText">상태: 연결 대기</div>

        <div class="controlRow">
            <button onclick="startTracking()">추적 시작</button>
            <button onclick="stopTracking()">추적 중지</button>
        </div>

        <div id="logBox"></div>
    </div>

    <script>
        const socketClient = new WebSocket("ws://127.0.0.1:8000/ws");
        const statusText = document.getElementById("statusText");
        const logBox = document.getElementById("logBox");

        let latitudeValue = 37.5665;
        let longitudeValue = 126.9780;
        let trackingTimer = null;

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

        function startTracking() {
            if (trackingTimer !== null) {
                return;
            }

            appendLog("systemLine", "시스템", "위치 추적 시작");

            trackingTimer = setInterval(function () {
                latitudeValue += 0.0003;
                longitudeValue += 0.0002;

                const locationPayload = {
                    user_id: 1,
                    lat: Number(latitudeValue.toFixed(6)),
                    lng: Number(longitudeValue.toFixed(6))
                };

                socketClient.send(JSON.stringify(locationPayload));
                appendLog(
                    "clientLine",
                    "클라이언트",
                    "위치 전송 → lat=" + locationPayload.lat + ", lng=" + locationPayload.lng
                );
            }, 2000);
        }

        function stopTracking() {
            if (trackingTimer === null) {
                return;
            }

            clearInterval(trackingTimer);
            trackingTimer = null;
            appendLog("systemLine", "시스템", "위치 추적 중지");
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
async def websocket_location(websocket: WebSocket):
    await websocket.accept()
    await websocket.send_text("관제 서버 연결 완료")

    try:
        while True:
            received_text = await websocket.receive_text()
            location_data = json.loads(received_text)

            user_id_value = location_data.get("user_id")
            latitude_value = location_data.get("lat")
            longitude_value = location_data.get("lng")

            response_message = (
                f"user_id={user_id_value}, "
                f"lat={latitude_value}, lng={longitude_value} 수신 완료"
            )

            await websocket.send_text(response_message)

    except WebSocketDisconnect:
        print("클라이언트 연결 종료")


if __name__ == "__main__":
    uvicorn.run("step153:app", host="127.0.0.1", port=8000, reload=True)