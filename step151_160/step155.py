from fastapi import FastAPI, WebSocket, WebSocketDisconnect
import redis.asyncio as redis
import asyncio

app = FastAPI()

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

clients = []


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    clients.append(websocket)
    print("웹소켓 연결됨")

    try:
        while True:
            message_text = await websocket.receive_text()
            print("받은 메시지:", message_text)

            await redis_client.publish("chat", message_text)

    except WebSocketDisconnect:
        print("웹소켓 연결 종료")
        if websocket in clients:
            clients.remove(websocket)
    except Exception as error:
        print("웹소켓 오류:", error)
        if websocket in clients:
            clients.remove(websocket)


async def redis_listener():
    pubsub = redis_client.pubsub()
    await pubsub.subscribe("chat")
    print("Redis 구독 시작")

    while True:
        message = await pubsub.get_message(ignore_subscribe_messages=True)

        if message:
            published_text = message["data"]
            print("Redis에서 받은 메시지:", published_text)

            disconnected_clients = []

            for connected_socket in clients:
                try:
                    await connected_socket.send_text(published_text)
                except Exception as error:
                    print("전송 실패:", error)
                    disconnected_clients.append(connected_socket)

            for disconnected_socket in disconnected_clients:
                if disconnected_socket in clients:
                    clients.remove(disconnected_socket)

        await asyncio.sleep(0.01)


@app.on_event("startup")
async def startup():
    print("FastAPI 시작")
    asyncio.create_task(redis_listener())