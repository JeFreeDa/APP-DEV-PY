from flask import Flask, request, render_template_string, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# MySQL 연결 문자열
app.config['SQLALCHEMY_DATABASE_URI'] = \
    'mysql+mysqlconnector://root:mysql@localhost/python200_db'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class Guestbook(db.Model):
    __tablename__ = 'guestbook'

    id = db.Column(db.Integer, primary_key=True)
    writer = db.Column(db.String(50), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime)


PAGE_HTML = """
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<title>70단계 ORM</title>
</head>
<body>

<h1>ORM 방명록</h1>

<form method="post" action="/create">
작성자:
<input type="text" name="writer" required>
<br><br>

내용:
<br>
<textarea name="message" rows="5" cols="40" required></textarea>
<br><br>

<button type="submit">등록</button>
</form>

<hr>

<table border="1">
<tr>
<th>ID</th>
<th>작성자</th>
<th>내용</th>
<th>작성일</th>
</tr>

{% for g in guestbook %}
<tr>
<td>{{ g.id }}</td>
<td>{{ g.writer }}</td>
<td>{{ g.message }}</td>
<td>{{ g.created_at }}</td>
</tr>
{% endfor %}

</table>

</body>
</html>
"""


@app.route("/")
def home():
    guestbook = Guestbook.query.order_by(Guestbook.id.desc()).all()
    return render_template_string(PAGE_HTML, guestbook=guestbook)


@app.route("/create", methods=["POST"])
def create():
    writer = request.form["writer"]
    message = request.form["message"]

    new_data = Guestbook(
        writer=writer,
        message=message
    )

    db.session.add(new_data)
    db.session.commit()

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True, port=8080)