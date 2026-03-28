from flask import Flask, jsonify, render_template_string

app = Flask(__name__)


@app.route("/")
def home():
    html = """
    <!doctype html>
    <html lang="ko">
    <head>
        <meta charset="utf-8">
        <title>84단계 - JSON 응답 처리</title>
    </head>
    <body>
        <h1>JSON 응답 처리</h1>

        <button type="button" onclick="loadProduct()">상품 정보 가져오기</button>

        <hr>

        <div id="resultBox">여기에 결과가 표시됩니다.</div>

        <script>
            async function loadProduct() {
                const response = await fetch("/api/product");
                const result = await response.json();

                const resultBox = document.getElementById("resultBox");

                resultBox.innerHTML = `
                    <p><b>상품번호:</b> ${result.id}</p>
                    <p><b>상품명:</b> ${result.name}</p>
                    <p><b>가격:</b> ${result.price}원</p>
                    <p><b>재고:</b> ${result.stock}개</p>
                    <p><b>상태:</b> ${result.message}</p>
                `;
            }
        </script>
    </body>
    </html>
    """
    return render_template_string(html)


@app.route("/api/product")
def api_product():
    return jsonify({
        "id": 1,
        "name": "사과",
        "price": 3000,
        "stock": 12,
        "message": "정상 응답"
    })


if __name__ == "__main__":
    app.run(debug=True)