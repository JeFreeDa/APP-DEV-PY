from flask import Flask, jsonify
import requests

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>94단계 - 공공데이터 OpenAPI</h1>
    <p><a href="/weather">날씨 API 호출</a></p>
    """


@app.route("/weather")
def weather_api():

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": 37.5665,
        "longitude": 126.9780,
        "current_weather": True
    }

    response = requests.get(url, params=params)

    data = response.json()

    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=True)