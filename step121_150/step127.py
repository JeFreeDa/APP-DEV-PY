from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from urllib.parse import urlencode

app = FastAPI(title="Step127 OAuth2 Login")


GOOGLE_CLIENT_ID = "your-client-id"
GOOGLE_REDIRECT_URI = "http://127.0.0.1:8000/auth/google/callback"


@app.get("/")
def home():
    return {
        "message": "127단계 OAuth2 로그인",
        "login_url": "/login/google"
    }


@app.get("/login/google")
def login_google():
    base_url = "https://accounts.google.com/o/oauth2/v2/auth"

    params = {
        "client_id": GOOGLE_CLIENT_ID,
        "redirect_uri": GOOGLE_REDIRECT_URI,
        "response_type": "code",
        "scope": "openid email profile",
        "access_type": "offline",
        "prompt": "consent"
    }

    login_url = f"{base_url}?{urlencode(params)}"

    return RedirectResponse(login_url)


@app.get("/auth/google/callback")
def google_callback(code: str):
    return {
        "message": "구글 인증 코드 수신 성공",
        "authorization_code": code
    }