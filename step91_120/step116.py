from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr

app = FastAPI(title="Step 116 Pytest Basic")


# =========================
# DTO
# =========================
class MemberCreateRequest(BaseModel):
    name: str
    email: EmailStr
    age: int


# =========================
# Service 함수
# =========================
def calculate_member_grade(age_value: int) -> str:
    if age_value < 0:
        raise ValueError("나이는 0 이상이어야 합니다.")

    if age_value < 20:
        return "YOUTH"
    if age_value < 60:
        return "ADULT"
    return "SENIOR"


def create_member_data(name_value: str, email_value: str, age_value: int) -> dict:
    if not name_value.strip():
        raise ValueError("이름은 비어 있을 수 없습니다.")

    if age_value <= 0:
        raise ValueError("나이는 1 이상이어야 합니다.")

    return {
        "name": name_value,
        "email": email_value,
        "age": age_value,
        "grade": calculate_member_grade(age_value)
    }


# =========================
# API
# =========================
@app.get("/")
def home():
    return {
        "message": "116단계 - pytest 기초",
        "endpoints": [
            "GET /health",
            "GET /members/grade/{age}",
            "POST /members/preview"
        ]
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/members/grade/{age}")
def get_member_grade(age: int):
    try:
        grade_value = calculate_member_grade(age)
        return {"age": age, "grade": grade_value}
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.post("/members/preview")
def preview_member(request_data: MemberCreateRequest):
    try:
        preview_result = create_member_data(
            name_value=request_data.name,
            email_value=request_data.email,
            age_value=request_data.age
        )
        return preview_result
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))