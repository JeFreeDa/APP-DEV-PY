from flask import Flask, redirect
from sqlalchemy import create_engine, text
import requests

app = Flask(__name__)

DB_USER = "root"
DB_PASSWORD = "mysql"
DB_HOST = "localhost"
DB_PORT = "3306"
DB_NAME = "python200_db"

DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL, echo=False)


@app.route("/")
def home():
    select_sql = text("""
        SELECT
            id,
            city_name,
            temperature,
            windspeed,
            weather_time,
            created_at
        FROM weather_history
        ORDER BY id DESC
        LIMIT 20
    """)

    with engine.connect() as connection:
        weather_rows = connection.execute(select_sql).mappings().all()

    row_html = ""
    for weather_row in weather_rows:
        row_html += f"""
        <tr>
            <td>{weather_row["id"]}</td>
            <td>{weather_row["city_name"]}</td>
            <td>{weather_row["temperature"]}</td>
            <td>{weather_row["windspeed"]}</td>
            <td>{weather_row["weather_time"]}</td>
            <td>{weather_row["created_at"]}</td>
        </tr>
        """

    return f"""
    <h1>95단계 - 날씨 정보 통합 앱</h1>
    <form method="post" action="/collect-weather">
        <button type="submit">서울 날씨 수집</button>
    </form>

    <h2>수집 이력</h2>
    <table border="1" cellpadding="8">
        <tr>
            <th>ID</th>
            <th>도시</th>
            <th>기온</th>
            <th>풍속</th>
            <th>날씨 시각</th>
            <th>저장 시각</th>
        </tr>
        {row_html}
    </table>
    """


@app.route("/collect-weather", methods=["POST"])
def collect_weather():
    api_url = "https://api.open-meteo.com/v1/forecast"

    query_params = {
        "latitude": 37.5665,
        "longitude": 126.9780,
        "current_weather": True
    }

    response = requests.get(api_url, params=query_params, timeout=10)
    weather_json = response.json()

    current_weather = weather_json["current_weather"]

    insert_sql = text("""
        INSERT INTO weather_history (
            city_name,
            temperature,
            windspeed,
            weather_time
        ) VALUES (
            :city_name,
            :temperature,
            :windspeed,
            :weather_time
        )
    """)

    with engine.begin() as connection:
        connection.execute(insert_sql, {
            "city_name": "서울",
            "temperature": current_weather["temperature"],
            "windspeed": current_weather["windspeed"],
            "weather_time": current_weather["time"]
        })

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)