from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "101단계 성공 - FastAPI 서버가 정상 실행되었습니다."}