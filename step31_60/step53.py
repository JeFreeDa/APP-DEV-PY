from flask import Flask, request

app = Flask(__name__)


@app.route("/")
def home():
    name = request.args.get("name")
    age = request.args.get("age")

    return f"이름: {name}, 나이: {age}"


if __name__ == "__main__":
    app.run(port=5000, debug=True)