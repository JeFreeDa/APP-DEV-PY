from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse

app = FastAPI()

documents = [
    {"title": "AI 기반 경제 분석", "content": "CLR 지수와 인구 구조 분석 시스템"},
    {"title": "이미지 유사도 검색", "content": "디자인 이미지 AI 검색 시스템"},
    {"title": "자동 번역 플랫폼", "content": "다국어 번역 인사이트 허브"},
    {"title": "실시간 채팅 서버", "content": "WebSocket 기반 실시간 메시징"},
    {"title": "데이터 시각화 대시보드", "content": "Chart.js 기반 분석 그래프"},
    {"title": "검색 엔진 설계", "content": "유사도 기반 문서 검색 시스템"},
]


def calculate_score(query: str, text: str) -> int:
    score = 0
    query_words = query.lower().split()
    text_lower = text.lower()

    for word in query_words:
        if word in text_lower:
            score += 10

    return score


def search_documents(query: str):
    results = []

    for doc in documents:
        score = (
            calculate_score(query, doc["title"]) * 2
            + calculate_score(query, doc["content"])
        )

        if score > 0:
            results.append(
                {
                    "title": doc["title"],
                    "content": doc["content"],
                    "score": score,
                }
            )

    results.sort(key=lambda x: x["score"], reverse=True)
    return results


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>163단계 - 검색 엔진</title>
        <style>
            body { font-family: Arial; max-width: 800px; margin: 40px auto; }
            input { width: 100%; padding: 10px; font-size: 16px; }
            button { margin-top: 10px; padding: 10px 16px; }
            .result { margin-top: 20px; padding: 15px; border: 1px solid #ccc; }
            .score { color: #888; font-size: 12px; }
        </style>
    </head>
    <body>
        <h1>검색 엔진 프로토타입</h1>
        <form method="post" action="/search">
            <input type="text" name="query" placeholder="검색어 입력" required>
            <button type="submit">검색</button>
        </form>
    </body>
    </html>
    """


@app.post("/search", response_class=HTMLResponse)
def search(query: str = Form(...)):
    results = search_documents(query)

    html_results = ""

    for r in results:
        html_results += f"""
        <div class="result">
            <h3>{r['title']}</h3>
            <p>{r['content']}</p>
            <div class="score">score: {r['score']}</div>
        </div>
        """

    if not results:
        html_results = "<p>검색 결과 없음</p>"

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>검색 결과</title>
    </head>
    <body>
        <h1>검색 결과</h1>
        {html_results}
        <br>
        <a href="/">다시 검색</a>
    </body>
    </html>
    """