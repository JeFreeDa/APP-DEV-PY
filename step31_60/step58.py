from flask import Flask, request, make_response

app = Flask(__name__)


@app.route("/")
def home():
    username = request.cookies.get("username")

    if username:
        return f"쿠키에 저장된 사용자: {username}"
    else:
        return "쿠키가 없습니다."


@app.route("/set")
def set_cookie():
    response = make_response("쿠키가 저장되었습니다.")
    response.set_cookie("username", "억만장자님")
    return response


@app.route("/delete")
def delete_cookie():
    response = make_response("쿠키 삭제 완료")
    response.set_cookie("username", "", expires=0)
    return response


if __name__ == "__main__":
    app.run(port=5000, debug=True)