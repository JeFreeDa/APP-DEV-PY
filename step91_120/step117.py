from fastapi import FastAPI
import logging

# -----------------------------
# 로그 설정
# -----------------------------
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)

app = FastAPI()


@app.get("/")
def home():
    logger.info("홈 API 호출")
    return {"message": "117단계 - logging 적용"}


@app.get("/users")
def get_users():
    logger.info("사용자 조회 API 호출")
    return {"users": ["Billionaire", "Developer"]}


@app.get("/error")
def error_test():
    try:
        10 / 0
    except Exception as e:
        logger.error(f"에러 발생: {str(e)}")
        return {"error": "에러 테스트 완료"}