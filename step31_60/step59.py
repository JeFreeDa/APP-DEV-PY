from flask import Flask, session, redirect, url_for, request

app = Flask(__name__)
app.secret_key = "secret_key"


@app.before_request
def check_login():
    allowed_paths = ["/login"]

    if request.path not in allowed_paths:
        if "user" not in session:
            return redirect(url_for("login"))


@app.route("/")
def home():
    return f"환영합니다, {session['user']}님"


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        session["user"] = username
        return redirect(url_for("home"))

    return """
    <form method="post">
        이름: <input type="text" name="username">
        <button type="submit">로그인</button>
    </form>
    """


@app.route("/logout")
def logout():
    session.pop("user", None)
    return "로그아웃 완료"


if __name__ == "__main__":
    app.run(port=5000, debug=True)