from flask import Flask, jsonify, render_template_string
import pymysql

app = Flask(__name__)


def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="mysql",
        database="python200_db",
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor
    )


@app.route("/")
def home():
    html = """
    <!doctype html>
    <html lang="ko">
    <head>
        <meta charset="utf-8">
        <title>88단계 - Chart.js 연동</title>
        <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    </head>
    <body>
        <h1>상품 재고 차트</h1>

        <div style="width: 800px;">
            <canvas id="stockChart"></canvas>
        </div>

        <script>
            async function loadChartData() {
                const response = await fetch("/api/chart-data");
                const result = await response.json();

                const productNames = [];
                const stockValues = [];

                for (const item of result.data) {
                    productNames.push(item.name);
                    stockValues.push(item.stock);
                }

                const chartCanvas = document.getElementById("stockChart");

                new Chart(chartCanvas, {
                    type: "bar",
                    data: {
                        labels: productNames,
                        datasets: [
                            {
                                label: "상품 재고 수량",
                                data: stockValues,
                                borderWidth: 1
                            }
                        ]
                    },
                    options: {
                        responsive: true,
                        scales: {
                            y: {
                                beginAtZero: true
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
    return render_template_string(html)


@app.route("/api/chart-data")
def chart_data():
    conn = get_connection()
    cursor = conn.cursor()

    sql = """
        select id, name, stock
        from products
        order by id asc
    """
    cursor.execute(sql)
    product_list = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify({
        "success": True,
        "data": product_list
    })


if __name__ == "__main__":
    app.run(debug=True)