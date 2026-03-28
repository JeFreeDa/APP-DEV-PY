from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    name = "억만장자님"
    age = 30

    return render_template("index.html", name=name, age=age)


if __name__ == "__main__":
    app.run(port=5000, debug=True)