from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn
import threading

member_app = FastAPI()
order_app = FastAPI()


MEMBER_DATA = [
    {"id": 1, "name": "억만장자", "grade": "VIP"},
    {"id": 2, "name": "티", "grade": "ADMIN"},
]

ORDER_DATA = [
    {"order_id": 101, "member_id": 1, "product": "AI 분석기", "price": 99000},
    {"order_id": 102, "member_id": 1, "product": "지도 시각화 시스템", "price": 149000},
    {"order_id": 103, "member_id": 2, "product": "관리자 도구", "price": 59000},
]


@member_app.get("/members")
def get_members():
    return {"service": "member-service", "data": MEMBER_DATA}


@member_app.get("/", response_class=HTMLResponse)
def member_home():
    return """
    <html>
    <head>
        <meta charset="UTF-8">
        <title>167단계 - 회원 서비스</title>
        <style>
            body { font-family: Arial; max-width: 800px; margin: 40px auto; }
            h1 { margin-bottom: 10px; }
            pre {
                background: #f4f4f4;
                padding: 16px;
                border-radius: 8px;
                border: 1px solid #ddd;
            }
        </style>
    </head>
    <body>
        <h1>167단계 - 회원 서비스</h1>
        <p>이 서버는 회원 정보만 담당합니다.</p>
        <p><a href="/members">/members API 보기</a></p>
        <pre>
역할:
- 회원 목록 제공
- 회원 정보 관리
- 회원 관련 기능 담당
        </pre>
    </body>
    </html>
    """


@order_app.get("/orders")
def get_orders():
    return {"service": "order-service", "data": ORDER_DATA}


@order_app.get("/", response_class=HTMLResponse)
def order_home():
    return """
    <html>
    <head>
        <meta charset="UTF-8">
        <title>167단계 - 주문 서비스</title>
        <style>
            body { font-family: Arial; max-width: 800px; margin: 40px auto; }
            h1 { margin-bottom: 10px; }
            pre {
                background: #f4f4f4;
                padding: 16px;
                border-radius: 8px;
                border: 1px solid #ddd;
            }
        </style>
    </head>
    <body>
        <h1>167단계 - 주문 서비스</h1>
        <p>이 서버는 주문 정보만 담당합니다.</p>
        <p><a href="/orders">/orders API 보기</a></p>
        <pre>
역할:
- 주문 목록 제공
- 주문 정보 관리
- 주문 관련 기능 담당
        </pre>
    </body>
    </html>
    """


def run_member_service():
    uvicorn.run(member_app, host="127.0.0.1", port=8001)


def run_order_service():
    uvicorn.run(order_app, host="127.0.0.1", port=8002)


if __name__ == "__main__":
    member_thread = threading.Thread(target=run_member_service)
    order_thread = threading.Thread(target=run_order_service)

    member_thread.start()
    order_thread.start()

    member_thread.join()
    order_thread.join()