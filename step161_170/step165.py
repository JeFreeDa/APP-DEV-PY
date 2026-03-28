from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import json

app = FastAPI()


@app.get("/", response_class=HTMLResponse)
def home():
    months = ["1월", "2월", "3월", "4월", "5월", "6월"]
    clr_scores = [0.42, 0.45, 0.47, 0.50, 0.53, 0.55]
    search_counts = [120, 150, 180, 210, 250, 300]

    months_json = json.dumps(months, ensure_ascii=False)
    clr_scores_json = json.dumps(clr_scores)
    search_counts_json = json.dumps(search_counts)

    return f"""
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <title>165단계 - Plotly 복합 그래프</title>
        <script src="https://cdn.plot.ly/plotly-2.35.2.min.js"></script>
        <style>
            body {{
                font-family: Arial, sans-serif;
                max-width: 1100px;
                margin: 40px auto;
            }}
            #chart {{
                width: 100%;
                height: 600px;
            }}
        </style>
    </head>
    <body>
        <h1>165단계 - 데이터 시각화 심화</h1>
        <p>CLR 지수와 검색량을 하나의 복합 그래프로 표시합니다.</p>

        <div id="chart"></div>

        <script>
            const monthLabels = {months_json};
            const clrValues = {clr_scores_json};
            const searchValues = {search_counts_json};

            const clrTrace = {{
                x: monthLabels,
                y: clrValues,
                type: "scatter",
                mode: "lines+markers",
                name: "CLR 지수"
            }};

            const searchTrace = {{
                x: monthLabels,
                y: searchValues,
                type: "bar",
                name: "검색량"
            }};

            const data = [searchTrace, clrTrace];

            const layout = {{
                title: "월별 CLR 지수와 검색량",
                xaxis: {{
                    title: "월"
                }},
                yaxis: {{
                    title: "검색량"
                }},
                yaxis2: {{
                    title: "CLR 지수",
                    overlaying: "y",
                    side: "right"
                }}
            }};

            clrTrace.yaxis = "y2";

            Plotly.newPlot("chart", data, layout);
        </script>
    </body>
    </html>
    """