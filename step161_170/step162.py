from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse

app = FastAPI()


def fake_translate(text: str, lang: str) -> str:
    translations = {
        "en": f"[English] {text}",
        "ja": f"[日本語] {text}",
        "zh": f"[中文] {text}",
        "es": f"[Español] {text}",
        "fr": f"[Français] {text}",
    }

    return translations.get(lang, text)


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <title>162단계 - 자동 번역 시스템</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 40px auto;
            }
            textarea {
                width: 100%;
                height: 120px;
                padding: 10px;
            }
            select {
                padding: 8px;
                margin-top: 10px;
            }
            button {
                padding: 10px 16px;
                margin-top: 10px;
            }
            .box {
                margin-top: 20px;
                padding: 20px;
                border: 1px solid #ccc;
                border-radius: 8px;
                background: #f9f9f9;
            }
        </style>
    </head>
    <body>
        <h1>162단계 - 자동 번역 시스템</h1>

        <form method="post" action="/translate">
            <textarea name="text" placeholder="번역할 문장을 입력하세요" required></textarea>

            <br>
            <select name="lang">
                <option value="en">영어</option>
                <option value="ja">일본어</option>
                <option value="zh">중국어</option>
                <option value="es">스페인어</option>
                <option value="fr">프랑스어</option>
            </select>

            <br>
            <button type="submit">번역하기</button>
        </form>
    </body>
    </html>
    """


@app.post("/translate", response_class=HTMLResponse)
def translate(text: str = Form(...), lang: str = Form(...)):
    translated = fake_translate(text, lang)

    return f"""
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <title>번역 결과</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 40px auto;
            }}
            .box {{
                padding: 20px;
                border: 1px solid #ccc;
                border-radius: 8px;
                background: #f9f9f9;
            }}
        </style>
    </head>
    <body>
        <h1>번역 결과</h1>

        <div class="box">
            <p><strong>원문:</strong> {text}</p>
            <p><strong>번역:</strong> {translated}</p>
        </div>

        <br>
        <a href="/">다시 번역하기</a>
    </body>
    </html>
    """