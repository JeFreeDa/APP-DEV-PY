from flask import Flask, request, session, jsonify, render_template_string
import pymysql

app = Flask(__name__)
app.secret_key = "billionaire_step83_secret_key"


def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="mysql",
        database="python200_db",
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor
    )


@app.route("/products")
def products():
    conn = get_connection()
    cursor = conn.cursor()

    sql = """
        select id, name, price, stock
        from products
        order by id asc
    """
    cursor.execute(sql)
    product_list = cursor.fetchall()

    cursor.close()
    conn.close()

    html = """
    <!doctype html>
    <html lang="ko">
    <head>
        <meta charset="utf-8">
        <title>83단계 - Ajax 장바구니</title>
    </head>
    <body>
        <h1>상품 목록</h1>
        <p><a href="/cart">장바구니 보기</a></p>
        <hr>

        <div id="messageBox" style="margin-bottom:20px; color:blue;"></div>

        {% for product in product_list %}
            <div style="margin-bottom:12px; padding:10px; border:1px solid #ccc;">
                <p><b>상품번호:</b> {{ product.id }}</p>
                <p><b>상품명:</b> {{ product.name }}</p>
                <p><b>가격:</b> {{ product.price }}원</p>
                <p><b>재고:</b> {{ product.stock }}개</p>

                <button type="button" onclick="addToCart({{ product.id }})">
                    장바구니 담기
                </button>
            </div>
        {% endfor %}

        <script>
            async function addToCart(productId) {
                const response = await fetch("/api/cart/add", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        product_id: productId
                    })
                });

                const result = await response.json();

                const messageArea = document.getElementById("messageBox");

                if (result.success) {
                    messageArea.innerText = result.message + " / 현재 장바구니 수: " + result.cart_count;
                } else {
                    messageArea.innerText = "실패: " + result.message;
                }
            }
        </script>
    </body>
    </html>
    """
    return render_template_string(html, product_list=product_list)


@app.route("/api/cart/add", methods=["POST"])
def api_cart_add():
    request_data = request.get_json()

    if not request_data:
        return jsonify({
            "success": False,
            "message": "JSON 데이터가 없습니다."
        }), 400

    product_id = request_data.get("product_id")

    if not product_id:
        return jsonify({
            "success": False,
            "message": "product_id가 없습니다."
        }), 400

    cart = session.get("cart", [])
    cart.append(str(product_id))
    session["cart"] = cart

    return jsonify({
        "success": True,
        "message": "장바구니에 담았습니다.",
        "cart_count": len(cart)
    })


@app.route("/cart")
def cart():
    cart = session.get("cart", [])

    if not cart:
        return """
        <h1>장바구니</h1>
        <p>장바구니가 비어 있습니다.</p>
        <a href="/products">상품 목록으로 돌아가기</a>
        """

    conn = get_connection()
    cursor = conn.cursor()

    placeholders = ",".join(["%s"] * len(cart))
    sql = f"""
        select id, name, price, stock
        from products
        where id in ({placeholders})
        order by id asc
    """
    cursor.execute(sql, cart)
    cart_items = cursor.fetchall()

    cursor.close()
    conn.close()

    total_price = 0
    for item in cart_items:
        total_price += item["price"]

    html = """
    <h1>장바구니</h1>
    <a href="/products">상품 목록으로 돌아가기</a>
    <hr>

    {% for item in cart_items %}
        <div style="margin-bottom:12px; padding:10px; border:1px solid #ccc;">
            <p><b>상품번호:</b> {{ item.id }}</p>
            <p><b>상품명:</b> {{ item.name }}</p>
            <p><b>가격:</b> {{ item.price }}원</p>
            <p><b>재고:</b> {{ item.stock }}개</p>
        </div>
    {% endfor %}

    <h3>총액: {{ total_price }}원</h3>
    """
    return render_template_string(html, cart_items=cart_items, total_price=total_price)


@app.route("/")
def home():
    return products()


if __name__ == "__main__":
    app.run(debug=True)