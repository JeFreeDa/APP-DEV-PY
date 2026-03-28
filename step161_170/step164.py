from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse

app = FastAPI()

search_logs = {}

documents = [
    {"title": "AI 경제 분석", "content": "CLR 인구 구조"},
    {"title": "이미지 검색", "content": "AI 디자인 검색"},
    {"title": "번역 시스템", "content": "다국어 번역"},
    {"title": "채팅 서버", "content": "WebSocket 실시간"},
]


def record_search(query: str):
    query_lower = query.lower()

    if query_lower in search_logs:
        search_logs[query_lower] += 1
    else:
        search_logs[query_lower] = 1


def get_top_keywords():
    return sorted(
        search_logs.items(),
        key=lambda item: item[1],
        reverse=True
    )[:5]


def search_docs(query: str):
    results = []
    for doc in documents:
        if query.lower() in doc["title"].lower() or query.lower() in doc["content"].lower():
            results.append(doc)
    return results


@app.get("/", response_class=HTMLResponse)
def home():
    top_keywords = get_top_keywords()

    top_html = ""
    for word, count in top_keywords:
        top_html += f"<li>{word} ({count})</li>"

    return f"""
    <html>
    <head>
        <meta charset="UTF-8">
        <title>164단계 인기 검색어</title>
    </head>
    <body>
        <h1>검색</h1>

        <form method="post" action="/search">
            <input type="text" name="query" required>
            <button type="submit">검색</button>
        </form>

        <h2>인기 검색어 TOP5</h2>
        <ol>
            {top_html}
        </ol>
    </body>
    </html>
    """


@app.post("/search", response_class=HTMLResponse)
def search(query: str = Form(...)):
    record_search(query)

    results = search_docs(query)

    result_html = ""
    for r in results:
        result_html += f"<p>{r['title']} - {r['content']}</p>"

    return f"""
    <html>
    <body>
        <h1>검색 결과</h1>
        {result_html}
        <br>
        <a href="/">뒤로가기</a>
    </body>
    </html>
    """