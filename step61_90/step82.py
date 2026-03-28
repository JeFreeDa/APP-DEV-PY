from flask import Flask, request, session, redirect, url_for, render_template_string
import pymysql

app = Flask(__name__)
app.secret_key = "billionaire_step82_secret_key"


def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="mysql",
        database="python200_db",
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=False
    )


@app.route("/")
def home():
    return redirect(url_for("products"))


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
            <p><b>현재 재고:</b> {{ item.stock }}개</p>
        </div>
    {% endfor %}

    <h3>총액: {{ total_price }}원</h3>

    <form method="post" action="/pay">
        <button type="submit">결제하기</button>
    </form>
    """
    return render_template_string(html, cart_items=cart_items, total_price=total_price)


@app.route("/pay", methods=["POST"])
def pay():
    cart = session.get("cart", [])

    if not cart:
        return """
        <h1>결제 실패</h1>
        <p>장바구니가 비어 있습니다.</p>
        <a href="/products">상품 목록으로 이동</a>
        """

    conn = get_connection()
    cursor = conn.cursor()

    try:
        # 1) 장바구니 상품 재고 확인
        checked_items = []
        total_price = 0

        for product_id in cart:
            select_sql = """
                select id, name, price, stock
                from products
                where id = %s
            """
            cursor.execute(select_sql, (product_id,))
            product = cursor.fetchone()

            if product is None:
                raise Exception(f"상품이 존재하지 않습니다. id={product_id}")

            if product["stock"] < 1:
                raise Exception(f"[{product['name']}] 재고가 부족합니다.")

            checked_items.append(product)
            total_price += product["price"]

        # 2) 재고 차감
        for product in checked_items:
            update_sql = """
                update products
                set stock = stock - 1
                where id = %s
            """
            cursor.execute(update_sql, (product["id"],))

        # 3) 모두 성공하면 commit
        conn.commit()

        # 4) 결제 완료 후 장바구니 비우기
        session["cart"] = []

        html = """
        <h1>결제 성공</h1>
        <p>결제가 완료되었습니다.</p>
        <p><b>결제 금액:</b> {{ total_price }}원</p>

        <h3>구매 상품</h3>
        {% for item in checked_items %}
            <div style="margin-bottom:12px; padding:10px; border:1px solid #ccc;">
                <p><b>상품번호:</b> {{ item.id }}</p>
                <p><b>상품명:</b> {{ item.name }}</p>
                <p><b>가격:</b> {{ item.price }}원</p>
            </div>
        {% endfor %}

        <a href="/products">상품 목록으로 돌아가기</a>
        """
        return render_template_string(
            html,
            total_price=total_price,
            checked_items=checked_items
        )

    except Exception as e:
        conn.rollback()
        return f"""
        <h1>결제 실패</h1>
        <p>{str(e)}</p>
        <a href="/cart">장바구니로 돌아가기</a>
        """

    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":
    app.run(debug=True)