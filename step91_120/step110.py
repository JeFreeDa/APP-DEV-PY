from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI(title="Step 110 RESTful API")


# =========================
# DTO
# =========================
class MemberCreateRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)
    email: str = Field(..., min_length=5, max_length=100)
    age: int = Field(..., ge=1, le=150)


class MemberUpdateRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)
    email: str = Field(..., min_length=5, max_length=100)
    age: int = Field(..., ge=1, le=150)


class MemberResponse(BaseModel):
    member_id: int
    name: str
    email: str
    age: int


# =========================
# 가짜 DB
# =========================
members_db = [
    {"member_id": 1, "name": "Billionaire", "email": "billionaire@test.com", "age": 30},
    {"member_id": 2, "name": "Alice", "email": "alice@test.com", "age": 25},
]

next_member_id = 3


# =========================
# Repository 역할 함수
# =========================
def find_all_members():
    return members_db


def find_member_by_id(member_id_value: int) -> Optional[dict]:
    for member_row in members_db:
        if member_row["member_id"] == member_id_value:
            return member_row
    return None


def save_member(name_value: str, email_value: str, age_value: int) -> dict:
    global next_member_id

    new_member = {
        "member_id": next_member_id,
        "name": name_value,
        "email": email_value,
        "age": age_value,
    }
    members_db.append(new_member)
    next_member_id += 1
    return new_member


def update_member(member_id_value: int, name_value: str, email_value: str, age_value: int) -> Optional[dict]:
    target_member = find_member_by_id(member_id_value)
    if target_member is None:
        return None

    target_member["name"] = name_value
    target_member["email"] = email_value
    target_member["age"] = age_value
    return target_member


def delete_member(member_id_value: int) -> bool:
    target_member = find_member_by_id(member_id_value)
    if target_member is None:
        return False

    members_db.remove(target_member)
    return True


# =========================
# Service 역할 함수
# =========================
def get_member_list_service():
    return find_all_members()


def get_member_detail_service(member_id_value: int):
    target_member = find_member_by_id(member_id_value)
    if target_member is None:
        raise HTTPException(status_code=404, detail="회원을 찾을 수 없습니다.")
    return target_member


def create_member_service(request_data: MemberCreateRequest):
    return save_member(
        name_value=request_data.name,
        email_value=request_data.email,
        age_value=request_data.age,
    )


def update_member_service(member_id_value: int, request_data: MemberUpdateRequest):
    updated_member = update_member(
        member_id_value=member_id_value,
        name_value=request_data.name,
        email_value=request_data.email,
        age_value=request_data.age,
    )
    if updated_member is None:
        raise HTTPException(status_code=404, detail="수정할 회원이 없습니다.")
    return updated_member


def delete_member_service(member_id_value: int):
    deleted = delete_member(member_id_value)
    if not deleted:
        raise HTTPException(status_code=404, detail="삭제할 회원이 없습니다.")
    return {"message": "회원 삭제 완료"}


# =========================
# REST API
# =========================
@app.get("/")
def home():
    return {
        "message": "110단계 RESTful API",
        "endpoints": [
            "GET /members",
            "GET /members/{member_id}",
            "POST /members",
            "PUT /members/{member_id}",
            "DELETE /members/{member_id}",
        ],
    }


@app.get("/members", response_model=list[MemberResponse])
def get_members():
    return get_member_list_service()


@app.get("/members/{member_id}", response_model=MemberResponse)
def get_member(member_id: int):
    return get_member_detail_service(member_id)


@app.post("/members", response_model=MemberResponse, status_code=status.HTTP_201_CREATED)
def create_member(request_data: MemberCreateRequest):
    return create_member_service(request_data)


@app.put("/members/{member_id}", response_model=MemberResponse)
def update_member_api(member_id: int, request_data: MemberUpdateRequest):
    return update_member_service(member_id, request_data)


@app.delete("/members/{member_id}")
def delete_member_api(member_id: int):
    return delete_member_service(member_id)