from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import requests
import uvicorn
import threading

member_app = FastAPI()
order_app = FastAPI()
gateway_app = FastAPI()


MEMBER_DATA = [
    {"id": 1, "name": "억만장자", "grade": "VIP"},
    {"id": 2, "name": "티", "grade": "ADMIN"},
]

ORDER_DATA = [
    {"order_id": 101, "member_id": 1, "product": "AI 분석기", "price": 99000},
    {"order_id": 102, "member_id": 1, "product": "지도 시각화", "price": 149000},
    {"order_id": 103, "member_id": 2, "product": "관리자 도구", "price": 59000},
]


@member_app.get("/members")
def members():
    return {"service": "member-service", "data": MEMBER_DATA}


@order_app.get("/orders")
def orders():
    return {"service": "order-service", "data": ORDER_DATA}


@gateway_app.get("/", response_class=HTMLResponse)
def gateway_home():
    return """
    <html>
    <head>
        <meta charset="UTF-8">
        <title>168단계 - API Gateway</title>
        <style>
            body { font-family: Arial; max-width: 900px; margin: 40px auto; }
            button { padding: 10px 16px; margin-right: 10px; }
            pre {
                background:#f4f4f4;
                padding:16px;
                border-radius:8px;
                border:1px solid #ddd;
                margin-top:15px;
            }
        </style>
    </head>
    <body>
        <h1>168단계 - API Gateway</h1>

        <button onclick="loadMembers()">회원 조회</button>
        <button onclick="loadOrders()">주문 조회</button>

        <pre id="result">Gateway를 통해 서비스 호출</pre>

        <script>
        async function loadMembers(){
            const res = await fetch("/api/members")
            const data = await res.json()
            document.getElementById("result").textContent =
                JSON.stringify(data, null, 2)
        }

        async function loadOrders(){
            const res = await fetch("/api/orders")
            const data = await res.json()
            document.getElementById("result").textContent =
                JSON.stringify(data, null, 2)
        }
        </script>
    </body>
    </html>
    """


@gateway_app.get("/api/members")
def gateway_members():
    res = requests.get("http://127.0.0.1:8001/members")
    return res.json()


@gateway_app.get("/api/orders")
def gateway_orders():
    res = requests.get("http://127.0.0.1:8002/orders")
    return res.json()


def run_member():
    uvicorn.run(member_app, host="127.0.0.1", port=8001)


def run_order():
    uvicorn.run(order_app, host="127.0.0.1", port=8002)


def run_gateway():
    uvicorn.run(gateway_app, host="127.0.0.1", port=8000)


if __name__ == "__main__":
    t1 = threading.Thread(target=run_member)
    t2 = threading.Thread(target=run_order)
    t3 = threading.Thread(target=run_gateway)

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()