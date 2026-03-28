from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse

app = FastAPI()


def generate_clr_report(clr_value: float) -> str:
    if clr_value >= 0.60:
        grade_text = "매우 높음"
        meaning_text = "경제 활동의 중심이 되는 핵심 연령층 비중이 매우 높은 상태입니다."
        outlook_text = "노동력, 소비력, 생산성 측면에서 비교적 강한 활력을 기대할 수 있습니다."
    elif clr_value >= 0.50:
        grade_text = "높음"
        meaning_text = "핵심 경제 인구 비중이 안정적으로 유지되는 구간입니다."
        outlook_text = "경제 구조가 비교적 건강하며, 내수와 생산 기반이 안정적일 가능성이 큽니다."
    elif clr_value >= 0.40:
        grade_text = "보통"
        meaning_text = "핵심 경제 인구 비중이 평균적인 수준입니다."
        outlook_text = "당장 큰 문제는 아니지만, 장기적으로는 인구 구조 변화를 주의 깊게 볼 필요가 있습니다."
    elif clr_value >= 0.30:
        grade_text = "낮음"
        meaning_text = "경제 활력을 이끄는 연령층 비중이 다소 부족한 상태입니다."
        outlook_text = "노동력 감소, 소비 둔화, 성장성 약화 가능성을 함께 점검해야 합니다."
    else:
        grade_text = "매우 낮음"
        meaning_text = "핵심 경제 인구 비중이 매우 낮은 위험 구간입니다."
        outlook_text = "장기적으로 생산 가능 인구 축소와 경제 활력 저하 가능성이 큽니다."

    return f"""
    <h3>CLR 분석 리포트</h3>
    <p><strong>입력 CLR:</strong> {clr_value:.2f}</p>
    <p><strong>등급:</strong> {grade_text}</p>
    <p><strong>해석:</strong> {meaning_text}</p>
    <p><strong>전망:</strong> {outlook_text}</p>
    """


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <title>160단계 - AI 기반 CLR 분석기</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 40px auto;
                line-height: 1.6;
            }
            input {
                width: 200px;
                padding: 8px;
                font-size: 16px;
            }
            button {
                padding: 8px 14px;
                font-size: 16px;
                cursor: pointer;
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
        <h1>160단계 - AI 기반 CLR 분석기</h1>
        <form method="post" action="/analyze">
            <p>CLR 값을 입력하세요.</p>
            <input type="number" name="clr" step="0.01" placeholder="예: 0.47" required>
            <button type="submit">분석하기</button>
        </form>
    </body>
    </html>
    """


@app.post("/analyze", response_class=HTMLResponse)
def analyze(clr: float = Form(...)):
    report_html = generate_clr_report(clr)

    return f"""
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <title>CLR 분석 결과</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 40px auto;
                line-height: 1.6;
            }}
            .box {{
                margin-top: 20px;
                padding: 20px;
                border: 1px solid #ccc;
                border-radius: 8px;
                background: #f9f9f9;
            }}
            a {{
                display: inline-block;
                margin-top: 20px;
            }}
        </style>
    </head>
    <body>
        <div class="box">
            {report_html}
        </div>
        <a href="/">다시 입력하기</a>
    </body>
    </html>
    """