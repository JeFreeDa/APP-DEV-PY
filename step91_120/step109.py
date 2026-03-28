from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from jinja2 import Template

app = FastAPI()


@app.get("/", response_class=HTMLResponse)
def home():
    member_list = [
        {"name": "Billionaire", "role": "admin", "active": True},
        {"name": "Alice", "role": "user", "active": True},
        {"name": "Bob", "role": "user", "active": False},
    ]

    page_title = "109단계 - Jinja2 서버 렌더링 심화"

    html_template = """
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{{ title }}</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 40px auto;
                padding: 20px;
                background-color: #f7f7f7;
            }
            .card {
                background: white;
                border-radius: 12px;
                padding: 20px;
                box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
            }
            h1 {
                margin-top: 0;
            }
            ul {
                padding-left: 20px;
            }
            li {
                margin-bottom: 12px;
            }
            .active {
                color: blue;
                font-weight: bold;
            }
            .inactive {
                color: red;
                font-weight: bold;
            }
            .role {
                color: #555;
            }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>{{ title }}</h1>
            <p>서버가 Jinja2로 HTML을 조립해서 내려준 화면입니다.</p>

            <h2>회원 목록</h2>
            <ul>
                {% for member in members %}
                    <li>
                        이름: {{ member.name }} /
                        권한: <span class="role">{{ member.role }}</span> /
                        상태:
                        {% if member.active %}
                            <span class="active">활성</span>
                        {% else %}
                            <span class="inactive">비활성</span>
                        {% endif %}
                    </li>
                {% endfor %}
            </ul>

            <hr>

            <p>총 회원 수: {{ members|length }}명</p>
        </div>
    </body>
    </html>
    """

    template = Template(html_template)
    rendered_html = template.render(title=page_title, members=member_list)

    return rendered_html