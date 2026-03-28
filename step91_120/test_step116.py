from fastapi.testclient import TestClient
from step116 import app, calculate_member_grade, create_member_data

client = TestClient(app)


# =========================
# 함수 테스트
# =========================
def test_calculate_member_grade_youth():
    assert calculate_member_grade(17) == "YOUTH"


def test_calculate_member_grade_adult():
    assert calculate_member_grade(30) == "ADULT"


def test_calculate_member_grade_senior():
    assert calculate_member_grade(65) == "SENIOR"


def test_calculate_member_grade_invalid():
    try:
        calculate_member_grade(-1)
        assert False
    except ValueError as error:
        assert str(error) == "나이는 0 이상이어야 합니다."


def test_create_member_data_success():
    member_result = create_member_data(
        name_value="Billionaire",
        email_value="billionaire@test.com",
        age_value=30
    )

    assert member_result["name"] == "Billionaire"
    assert member_result["email"] == "billionaire@test.com"
    assert member_result["age"] == 30
    assert member_result["grade"] == "ADULT"


def test_create_member_data_invalid_age():
    try:
        create_member_data(
            name_value="Billionaire",
            email_value="billionaire@test.com",
            age_value=0
        )
        assert False
    except ValueError as error:
        assert str(error) == "나이는 1 이상이어야 합니다."


# =========================
# API 테스트
# =========================
def test_health_api():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_grade_api_success():
    response = client.get("/members/grade/25")

    assert response.status_code == 200
    assert response.json() == {
        "age": 25,
        "grade": "ADULT"
    }


def test_grade_api_fail():
    response = client.get("/members/grade/-3")

    assert response.status_code == 400
    assert response.json() == {
        "detail": "나이는 0 이상이어야 합니다."
    }


def test_preview_member_api_success():
    response = client.post(
        "/members/preview",
        json={
            "name": "Alice",
            "email": "alice@test.com",
            "age": 22
        }
    )

    assert response.status_code == 200
    assert response.json() == {
        "name": "Alice",
        "email": "alice@test.com",
        "age": 22,
        "grade": "ADULT"
    }