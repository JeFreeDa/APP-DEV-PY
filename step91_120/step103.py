from fastapi import FastAPI, APIRouter

app = FastAPI()

users_router = APIRouter()
items_router = APIRouter()


@users_router.get("/users")
def get_users():
    return {"message": "사용자 목록"}


@items_router.get("/items")
def get_items():
    return {"message": "상품 목록"}


app.include_router(users_router)
app.include_router(items_router)