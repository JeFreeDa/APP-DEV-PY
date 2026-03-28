from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class UserCreate(BaseModel):
    username: str
    age: int


@app.post("/users")
def create_user(user: UserCreate):
    return {
        "username": user.username,
        "age": user.age
    }