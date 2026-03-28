from typing import Optional
import re

from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field, field_validator, model_validator

app = FastAPI(title="Step125 Validator API")


class SignUpRequest(BaseModel):
    username: str = Field(..., min_length=2, max_length=20)
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=30)
    password_confirm: str
    age: int = Field(..., ge=1, le=120)
    phone: Optional[str] = None

    @field_validator("username")
    @classmethod
    def validate_username(cls, value: str) -> str:
        cleaned_value = value.strip()

        if not cleaned_value:
            raise ValueError("이름은 비어 있을 수 없습니다.")

        if len(cleaned_value) < 2:
            raise ValueError("이름은 2자 이상이어야 합니다.")

        return cleaned_value

    @field_validator("password")
    @classmethod
    def validate_password(cls, value: str) -> str:
        if " " in value:
            raise ValueError("비밀번호에는 공백을 넣을 수 없습니다.")

        has_english = re.search(r"[A-Za-z]", value)
        has_number = re.search(r"\d", value)

        if not has_english or not has_number:
            raise ValueError("비밀번호는 영문과 숫자를 모두 포함해야 합니다.")

        return value

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value: Optional[str]) -> Optional[str]:
        if value is None or value == "":
            return value

        cleaned_value = value.strip()

        if not re.fullmatch(r"^\d{3}-\d{3,4}-\d{4}$", cleaned_value):
            raise ValueError("전화번호 형식은 010-1234-5678 이어야 합니다.")

        return cleaned_value

    @model_validator(mode="after")
    def validate_password_match(self) -> "SignUpRequest":
        if self.password != self.password_confirm:
            raise ValueError("비밀번호와 비밀번호 확인이 일치하지 않습니다.")

        return self


class SignUpResponse(BaseModel):
    message: str
    username: str
    email: str
    age: int


@app.get("/")
def home():
    return {
        "message": "125단계 - Pydantic Validator",
        "test_url": "/docs"
    }


@app.post("/signup", response_model=SignUpResponse)
def signup(request_data: SignUpRequest):
    return SignUpResponse(
        message="회원가입 검증 통과",
        username=request_data.username,
        email=request_data.email,
        age=request_data.age
    )