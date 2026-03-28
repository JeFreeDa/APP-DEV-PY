from flask import Flask, request, session, redirect, url_for, render_template_string
import pymysql

app = Flask(__name__)
app.secret_key = "billionaire_step81_secret_key"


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
    <h1>상품 목록</h1>
    <a href="/cart">장바구니 보기</a>
    <hr>

    {% for product in product_list %}
        <div style="margin-bottom:12px; padding:10px; border:1px solid #ccc;">
            <p><b>상품번호:</b> {{ product.id }}</p>
            <p><b>상품명:</b> {{ product.name }}</p>
            <p><b>가격:</b> {{ product.price }}원</p>
            <p><b>재고:</b> {{ product.stock }}개</p>

            <form method="post" action="/cart/add">
                <input type="hidden" name="product_id" value="{{ product.id }}">
                <button type="submit">장바구니 담기</button>
            </form>
        </div>
    {% endfor %}
    """
    return render_template_string(html, product_list=product_list)


@app.route("/cart/add", methods=["POST"])
def cart_add():
    product_id = request.form.get("product_id")

    if not product_id:
        return "product_id가 없습니다."

    cart = session.get("cart", [])
    cart.append(str(product_id))
    session["cart"] = cart

    return redirect(url_for("cart"))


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
    return redirect(url_for("products"))


if __name__ == "__main__":
    app.run(debug=True)