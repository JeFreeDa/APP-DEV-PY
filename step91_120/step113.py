from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials
import bcrypt
import secrets

app = FastAPI(title="Step 113 Role Authorization")

security = HTTPBasic()


# =========================
# 사용자 저장소 (role 추가)
# =========================
users_db = {
    "billionaire": {
        "username": "billionaire",
        "password_hash": bcrypt.hashpw("1234".encode(), bcrypt.gensalt()),
        "role": "ADMIN"
    },
    "alice": {
        "username": "alice",
        "password_hash": bcrypt.hashpw("1111".encode(), bcrypt.gensalt()),
        "role": "USER"
    }
}


# =========================
# 인증
# =========================
def authenticate(credentials: HTTPBasicCredentials = Depends(security)):
    username_value = credentials.username
    password_value = credentials.password

    user_row = users_db.get(username_value)

    if user_row is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="인증 실패"
        )

    password_ok = bcrypt.checkpw(
        password_value.encode(),
        user_row["password_hash"]
    )

    username_ok = secrets.compare_digest(username_value, user_row["username"])

    if not username_ok or not password_ok:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="인증 실패"
        )

    return user_row


# =========================
# 권한 체크
# =========================
def require_admin(user=Depends(authenticate)):
    if user["role"] != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="관리자 권한 필요"
        )
    return user


# =========================
# 공개 API
# =========================
@app.get("/")
def home():
    return {
        "message": "113단계 Role Authorization",
        "roles": ["USER", "ADMIN"]
    }


# =========================
# 로그인 사용자 API
# =========================
@app.get("/profile")
def profile(user=Depends(authenticate)):
    return {
        "username": user["username"],
        "role": user["role"]
    }


# =========================
# 관리자 전용 API
# =========================
@app.get("/admin/dashboard")
def admin_dashboard(user=Depends(require_admin)):
    return {
        "message": "관리자 전용 대시보드",
        "admin": user["username"]
    }


@app.delete("/admin/users/{username}")
def delete_user(username: str, user=Depends(require_admin)):
    if username in users_db:
        del users_db[username]
        return {"message": f"{username} 삭제 완료"}
    return {"message": "사용자 없음"}