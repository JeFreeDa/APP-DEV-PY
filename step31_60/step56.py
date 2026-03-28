from flask import Flask, render_template

app = Flask(__name__)


def get_user_data():
    user = {
        "name": "억만장자님",
        "job": "AI 서비스 기획자"
    }
    return user


@app.route("/")
def home():
    user = get_user_data()
    return render_template("step56.html", user=user)


if __name__ == "__main__":
    app.run(port=5000, debug=True)