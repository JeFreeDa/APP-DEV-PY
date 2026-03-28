from typing import Optional

from fastapi import FastAPI, Path, Query, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(
    title="Step126 Swagger/OpenAPI API",
    description="126단계 - FastAPI 자동 문서화 실습",
    version="1.0.0"
)


class ProductCreateRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, description="상품명")
    price: int = Field(..., ge=0, description="상품 가격")
    stock: int = Field(..., ge=0, description="재고 수량")
    description: Optional[str] = Field(default=None, max_length=200, description="상품 설명")


class ProductResponse(BaseModel):
    id: int
    name: str
    price: int
    stock: int
    description: Optional[str] = None


FAKE_PRODUCTS = [
    {
        "id": 1,
        "name": "노트북",
        "price": 1500000,
        "stock": 5,
        "description": "고성능 개발용 노트북"
    },
    {
        "id": 2,
        "name": "키보드",
        "price": 120000,
        "stock": 12,
        "description": "기계식 키보드"
    }
]


@app.get(
    "/",
    summary="홈",
    description="126단계 문서화 실습용 홈 API"
)
def home():
    return {
        "message": "126단계 - Swagger/OpenAPI 자동 문서화",
        "docs_url": "/docs",
        "openapi_url": "/openapi.json"
    }


@app.get(
    "/products",
    response_model=list[ProductResponse],
    summary="상품 목록 조회",
    description="등록된 상품 목록을 조회합니다."
)
def get_products(
    keyword: Optional[str] = Query(default=None, description="상품명 검색어"),
    min_price: Optional[int] = Query(default=None, ge=0, description="최소 가격")
):
    result_products = FAKE_PRODUCTS

    if keyword:
        result_products = [
            product for product in result_products
            if keyword.lower() in product["name"].lower()
        ]

    if min_price is not None:
        result_products = [
            product for product in result_products
            if product["price"] >= min_price
        ]

    return result_products


@app.get(
    "/products/{product_id}",
    response_model=ProductResponse,
    summary="상품 단건 조회",
    description="상품 ID로 단건 조회합니다."
)
def get_product(
    product_id: int = Path(..., ge=1, description="상품 ID")
):
    for product_data in FAKE_PRODUCTS:
        if product_data["id"] == product_id:
            return product_data

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="상품을 찾을 수 없습니다."
    )


@app.post(
    "/products",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
    summary="상품 등록",
    description="새 상품을 등록합니다."
)
def create_product(request_data: ProductCreateRequest):
    new_product_id = max(product["id"] for product in FAKE_PRODUCTS) + 1

    new_product = {
        "id": new_product_id,
        "name": request_data.name,
        "price": request_data.price,
        "stock": request_data.stock,
        "description": request_data.description
    }

    FAKE_PRODUCTS.append(new_product)
    return new_product