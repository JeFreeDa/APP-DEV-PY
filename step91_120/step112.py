from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials
import bcrypt
import secrets

app = FastAPI(title="Step 112 Authentication Wall")

security = HTTPBasic()


# =========================
# 가짜 사용자 저장소
# =========================
users_db = {
    "billionaire": {
        "username": "billionaire",
        "password_hash": bcrypt.hashpw("1234".encode("utf-8"), bcrypt.gensalt()),
        "display_name": "Billionaire",
    },
    "alice": {
        "username": "alice",
        "password_hash": bcrypt.hashpw("1111".encode("utf-8"), bcrypt.gensalt()),
        "display_name": "Alice",
    },
}


# =========================
# 인증 함수
# =========================
def authenticate_user(credentials: HTTPBasicCredentials = Depends(security)):
    username_value = credentials.username
    password_value = credentials.password

    user_row = users_db.get(username_value)

    if user_row is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="인증 실패",
            headers={"WWW-Authenticate": "Basic"},
        )

    password_ok = bcrypt.checkpw(
        password_value.encode("utf-8"),
        user_row["password_hash"]
    )

    username_ok = secrets.compare_digest(username_value, user_row["username"])

    if not username_ok or not password_ok:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="인증 실패",
            headers={"WWW-Authenticate": "Basic"},
        )

    return user_row


# =========================
# 공개 API
# =========================
@app.get("/")
def home():
    return {
        "message": "112단계 - 인증 시스템의 성벽 구축",
        "public_endpoints": [
            "GET /",
            "GET /public"
        ],
        "secure_endpoints": [
            "GET /secure/profile",
            "GET /secure/members"
        ]
    }


@app.get("/public")
def public_api():
    return {
        "message": "이 API는 누구나 접근 가능합니다."
    }


# =========================
# 보호 API
# =========================
@app.get("/secure/profile")
def secure_profile(login_user=Depends(authenticate_user)):
    return {
        "message": "인증 통과",
        "username": login_user["username"],
        "display_name": login_user["display_name"]
    }


@app.get("/secure/members")
def secure_members(login_user=Depends(authenticate_user)):
    return {
        "message": "보호된 회원 목록입니다.",
        "requested_by": login_user["username"],
        "members": [
            {"member_id": 1, "name": "Billionaire"},
            {"member_id": 2, "name": "Alice"},
            {"member_id": 3, "name": "Jordan"},
        ]
    }