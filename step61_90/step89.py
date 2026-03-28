from flask import Flask, jsonify, render_template_string
from sqlalchemy import create_engine, text

app = Flask(__name__)

# DB 연결 정보
DB_USER = "root"
DB_PASSWORD = "mysql"
DB_HOST = "localhost"
DB_PORT = "3306"
DB_NAME = "python200_db"

DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL, echo=False)

HTML_PAGE = """
<!doctype html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>89단계 - CLR 변화 추이 그래프</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 40px;
            background: #f7f7f7;
        }
        .wrap {
            max-width: 900px;
            margin: 0 auto;
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.08);
        }
        h1 {
            margin-bottom: 10px;
        }
        p {
            color: #555;
            margin-bottom: 30px;
        }
    </style>
</head>
<body>
    <div class="wrap">
        <h1>CLR 변화 추이 그래프</h1>
        <p>MySQL의 clr_history 테이블 데이터를 기반으로 월별 CLR 흐름을 시각화합니다.</p>
        <canvas id="clrChart"></canvas>
    </div>

    <script>
        async function loadChartData() {
            const response = await fetch("/api/clr-chart");
            const result = await response.json();

            const labels = result.map(item => item.label);
            const values = result.map(item => item.clr_value);

            const chartElement = document.getElementById("clrChart");

            new Chart(chartElement, {
                type: "line",
                data: {
                    labels: labels,
                    datasets: [{
                        label: "CLR 지수",
                        data: values,
                        borderWidth: 2,
                        tension: 0.2
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        legend: {
                            display: true
                        }
                    },
                    scales: {
                        y: {
                            beginAtZero: false
                        }
                    }
                }
            });
        }

        loadChartData();
    </script>
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(HTML_PAGE)


@app.route("/api/clr-chart")
def clr_chart():
    sql = text("""
        SELECT
            year,
            month,
            clr_value
        FROM clr_history
        ORDER BY year ASC, month ASC
    """)

    with engine.connect() as connection:
        rows = connection.execute(sql).mappings().all()

    chart_data = []
    for row in rows:
        chart_data.append({
            "label": f"{row['year']}-{str(row['month']).zfill(2)}",
            "clr_value": float(row["clr_value"])
        })

    return jsonify(chart_data)


if __name__ == "__main__":
    app.run(debug=True)