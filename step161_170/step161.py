from pathlib import Path
from uuid import uuid4
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

sample_designs = [
    {"name": "modern_blue_logo.png", "keywords": ["modern", "blue", "logo", "clean"]},
    {"name": "luxury_gold_brand.png", "keywords": ["luxury", "gold", "premium", "brand"]},
    {"name": "cute_pet_icon.png", "keywords": ["cute", "pet", "icon", "friendly"]},
    {"name": "fitness_black_poster.png", "keywords": ["fitness", "black", "strong", "poster"]},
    {"name": "tech_minimal_banner.png", "keywords": ["tech", "minimal", "banner", "simple"]},
]


def calculate_similarity(upload_filename: str, design_keywords: list[str]) -> int:
    lower_name = upload_filename.lower()
    score = 0

    for keyword in design_keywords:
        if keyword in lower_name:
            score += 25

    if score == 0:
        score = 10

    return min(score, 100)


def find_similar_designs(upload_filename: str) -> list[dict]:
    results = []

    for design in sample_designs:
        similarity_score = calculate_similarity(upload_filename, design["keywords"])
        results.append(
            {
                "name": design["name"],
                "score": similarity_score,
                "keywords": ", ".join(design["keywords"]),
            }
        )

    results.sort(key=lambda item: item["score"], reverse=True)
    return results[:3]


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <title>161단계 - 디자인 유사도 검색</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 900px;
                margin: 40px auto;
                line-height: 1.6;
            }
            h1 {
                margin-bottom: 10px;
            }
            .upload-box {
                padding: 20px;
                border: 1px solid #ccc;
                border-radius: 10px;
                background: #f9f9f9;
            }
            input[type="file"] {
                margin-top: 10px;
                margin-bottom: 15px;
            }
            button {
                padding: 10px 16px;
                cursor: pointer;
            }
        </style>
    </head>
    <body>
        <h1>161단계 - 이미지 인식 시스템</h1>
        <p>디자인 이미지를 업로드하면 가장 유사한 디자인 후보를 보여줍니다.</p>

        <div class="upload-box">
            <form action="/search" method="post" enctype="multipart/form-data">
                <input type="file" name="image_file" accept="image/*" required>
                <br>
                <button type="submit">유사 디자인 찾기</button>
            </form>
        </div>
    </body>
    </html>
    """


@app.post("/search", response_class=HTMLResponse)
async def search_similar_design(image_file: UploadFile = File(...)):
    unique_name = f"{uuid4().hex}_{image_file.filename}"
    save_path = UPLOAD_DIR / unique_name

    file_bytes = await image_file.read()
    save_path.write_bytes(file_bytes)

    top_results = find_similar_designs(image_file.filename)

    result_rows = ""
    for index_number, item in enumerate(top_results, start=1):
        result_rows += f"""
        <tr>
            <td>{index_number}</td>
            <td>{item['name']}</td>
            <td>{item['score']}%</td>
            <td>{item['keywords']}</td>
        </tr>
        """

    return f"""
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <title>유사 디자인 검색 결과</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                max-width: 1000px;
                margin: 40px auto;
                line-height: 1.6;
            }}
            .preview-box {{
                margin-bottom: 30px;
                padding: 20px;
                border: 1px solid #ccc;
                border-radius: 10px;
                background: #f9f9f9;
            }}
            img {{
                max-width: 300px;
                border-radius: 8px;
                border: 1px solid #ddd;
            }}
            table {{
                width: 100%;
                border-collapse: collapse;
                margin-top: 20px;
            }}
            th, td {{
                border: 1px solid #ccc;
                padding: 12px;
                text-align: left;
            }}
            th {{
                background: #efefef;
            }}
            a {{
                display: inline-block;
                margin-top: 20px;
            }}
        </style>
    </head>
    <body>
        <h1>유사 디자인 검색 결과</h1>

        <div class="preview-box">
            <p><strong>업로드 파일:</strong> {image_file.filename}</p>
            <p><strong>저장 파일명:</strong> {unique_name}</p>
            <img src="/uploads/{unique_name}" alt="업로드 이미지 미리보기">
        </div>

        <h2>상위 유사 디자인 후보</h2>
        <table>
            <thead>
                <tr>
                    <th>순위</th>
                    <th>디자인명</th>
                    <th>유사도</th>
                    <th>키워드</th>
                </tr>
            </thead>
            <tbody>
                {result_rows}
            </tbody>
        </table>

        <a href="/">다시 검색하기</a>
    </body>
    </html>
    """