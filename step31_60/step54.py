from flask import Flask, request

app = Flask(__name__)


@app.route("/")
def form():
    return """
    <h2>회원 입력</h2>
    <form method="post" action="/submit">
        이름: <input type="text" name="name"><br>
        나이: <input type="text" name="age"><br>
        <button type="submit">전송</button>
    </form>
    """


@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name")
    age = request.form.get("age")

    return f"이름: {name}, 나이: {age}"


if __name__ == "__main__":
    app.run(port=5000, debug=True)