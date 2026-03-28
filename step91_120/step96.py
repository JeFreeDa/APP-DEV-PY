from flask import Flask, request
import requests

app = Flask(__name__)


@app.route("/")
def home():
    keyword_value = request.args.get("keyword", "").strip()
    result_html = ""

    if keyword_value:
        api_url = "https://nominatim.openstreetmap.org/search"

        query_params = {
            "q": keyword_value,
            "format": "jsonv2",
            "limit": 10,
            "addressdetails": 1,
            "countrycodes": "kr"
        }

        request_headers = {
            "User-Agent": "step96-zip-search-app"
        }

        response = requests.get(
            api_url,
            params=query_params,
            headers=request_headers,
            timeout=10
        )

        location_list = response.json()

        for location_item in location_list:
            display_name_value = location_item.get("display_name", "주소 없음")
            latitude_value = location_item.get("lat", "")
            longitude_value = location_item.get("lon", "")

            address_info = location_item.get("address", {})
            postcode_value = address_info.get("postcode", "우편번호 없음")

            result_html += f"""
            <tr>
                <td>{display_name_value}</td>
                <td>{postcode_value}</td>
                <td>{latitude_value}</td>
                <td>{longitude_value}</td>
            </tr>
            """

    return f"""
    <h1>96단계 - 우편번호 검색 서비스</h1>

    <form method="get" action="/">
        <p>
            <input type="text" name="keyword" placeholder="예: 서울시청"
                   value="{keyword_value}">
            <button type="submit">검색</button>
        </p>
    </form>

    <table border="1" cellpadding="8">
        <tr>
            <th>주소</th>
            <th>우편번호</th>
            <th>위도</th>
            <th>경도</th>
        </tr>
        {result_html}
    </table>
    """


if __name__ == "__main__":
    app.run(debug=True)