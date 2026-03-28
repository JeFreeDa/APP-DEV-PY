from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# geo.json 파일을 같은 폴더의 static 폴더 안에 둡니다.
# 예: static/geo.json
app.mount("/static", StaticFiles(directory="static"), name="static")

WELFARE_DATA = [
    {
        "name": "서울 노인복지센터",
        "type": "노인복지",
        "x": 220,
        "y": 140,
        "desc": "노인 돌봄 및 복지 상담",
    },
    {
        "name": "인천 청년지원센터",
        "type": "청년복지",
        "x": 170,
        "y": 155,
        "desc": "청년 취업 및 창업 지원",
    },
    {
        "name": "대전 복지허브센터",
        "type": "종합복지",
        "x": 220,
        "y": 255,
        "desc": "복지 연계 및 행정 지원",
    },
    {
        "name": "광주 여성복지센터",
        "type": "여성복지",
        "x": 135,
        "y": 360,
        "desc": "여성 보호 및 상담 지원",
    },
    {
        "name": "대구 장애인복지관",
        "type": "장애인복지",
        "x": 305,
        "y": 305,
        "desc": "장애인 재활 및 생활 지원",
    },
    {
        "name": "부산 아동복지관",
        "type": "아동복지",
        "x": 360,
        "y": 390,
        "desc": "아동 보호 및 교육 지원",
    },
]


@app.get("/", response_class=HTMLResponse)
def home():
    return f"""
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <title>166단계 - 전국 복지 인프라 맵</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                max-width: 1200px;
                margin: 20px auto;
                padding: 0 20px;
            }}

            h1 {{
                margin-bottom: 10px;
            }}

            .toolbar {{
                display: flex;
                gap: 10px;
                flex-wrap: wrap;
                margin-bottom: 15px;
            }}

            button {{
                padding: 10px 14px;
                border: 1px solid #999;
                background: white;
                cursor: pointer;
                border-radius: 6px;
            }}

            button:hover {{
                background: #f3f3f3;
            }}

            #mapBox {{
                border: 1px solid #ccc;
                border-radius: 12px;
                overflow: hidden;
                background: #f8fafc;
            }}

            #mapTitle {{
                padding: 14px 18px;
                border-bottom: 1px solid #ddd;
                background: #f1f5f9;
                font-weight: bold;
            }}

            #mapArea {{
                position: relative;
                width: 100%;
                height: 760px;
                background: #eef6ff;
            }}

            #koreaSvg {{
                width: 100%;
                height: 100%;
                display: block;
            }}

            .region {{
                fill: #d1d5db;
                stroke: #6b7280;
                stroke-width: 1.2;
            }}

            .marker {{
                fill: #ef4444;
                stroke: #ffffff;
                stroke-width: 2;
                cursor: pointer;
            }}

            .marker:hover {{
                r: 11;
            }}

            #detail {{
                margin-top: 16px;
                padding: 16px;
                border: 1px solid #ddd;
                border-radius: 10px;
                background: #fff;
                min-height: 90px;
                line-height: 1.6;
            }}

            .info-box {{
                margin-top: 16px;
                padding: 16px;
                border: 1px solid #ddd;
                border-radius: 10px;
                background: #fafafa;
                line-height: 1.6;
            }}
        </style>
    </head>
    <body>
        <h1>166단계 - 전국 복지 인프라 맵</h1>
        <p>geo.json 기반 대한민국 지도 위에 복지 시설 레이어를 얹는 프로토타입입니다.</p>

        <div class="toolbar">
            <button onclick="showAll()">전체 보기</button>
            <button onclick="filterType('노인복지')">노인복지</button>
            <button onclick="filterType('아동복지')">아동복지</button>
            <button onclick="filterType('장애인복지')">장애인복지</button>
            <button onclick="filterType('청년복지')">청년복지</button>
            <button onclick="filterType('여성복지')">여성복지</button>
            <button onclick="filterType('종합복지')">종합복지</button>
        </div>

        <div id="mapBox">
            <div id="mapTitle">대한민국 복지 인프라 레이어</div>
            <div id="mapArea">
                <svg id="koreaSvg" viewBox="0 0 500 760"></svg>
            </div>
        </div>

        <div id="detail">
            <b>시설 상세 정보</b><br>
            마커를 클릭하면 시설 정보가 표시됩니다.
        </div>

        <div class="info-box">
            <b>현재 단계 핵심</b><br>
            1. geo.json 로 실제 대한민국 경계 출력<br>
            2. 시설 데이터 점 레이어 중첩<br>
            3. 복지 유형별 필터링<br>
            4. 클릭 시 상세 정보 출력
        </div>

        <script>
            const welfareData = {WELFARE_DATA};
            const svg = document.getElementById("koreaSvg");
            const detailBox = document.getElementById("detail");
            let markerElements = [];

            function showInfo(item) {{
                detailBox.innerHTML = `
                    <b>시설 상세 정보</b><br>
                    시설명: ${{item.name}}<br>
                    유형: ${{item.type}}<br>
                    설명: ${{item.desc}}
                `;
            }}

            function showAll() {{
                markerElements.forEach(marker => {{
                    marker.style.display = "block";
                }});
            }}

            function filterType(typeName) {{
                markerElements.forEach(marker => {{
                    if (marker.dataset.type === typeName) {{
                        marker.style.display = "block";
                    }} else {{
                        marker.style.display = "none";
                    }}
                }});
            }}

            function drawMarkers() {{
                welfareData.forEach(item => {{
                    const circle = document.createElementNS("http://www.w3.org/2000/svg", "circle");
                    circle.setAttribute("cx", item.x);
                    circle.setAttribute("cy", item.y);
                    circle.setAttribute("r", 9);
                    circle.setAttribute("class", "marker");
                    circle.dataset.type = item.type;
                    circle.addEventListener("click", () => showInfo(item));
                    svg.appendChild(circle);
                    markerElements.push(circle);
                }});
            }}

            function projectRing(ring, bounds, width, height) {{
                return ring.map(coord => {{
                    const lonValue = coord[0];
                    const latValue = coord[1];

                    const xValue =
                        ((lonValue - bounds.minLon) / (bounds.maxLon - bounds.minLon)) * width;

                    const yValue =
                        height - ((latValue - bounds.minLat) / (bounds.maxLat - bounds.minLat)) * height;

                    return [xValue, yValue];
                }});
            }}

            function ringToPath(ring) {{
                return ring.map((point, index) => {{
                    const prefix = index === 0 ? "M" : "L";
                    return `${{prefix}} ${{point[0]}} ${{point[1]}}`;
                }}).join(" ") + " Z";
            }}

            function calcBounds(geojson) {{
                let minLon = Infinity;
                let maxLon = -Infinity;
                let minLat = Infinity;
                let maxLat = -Infinity;

                geojson.features.forEach(feature => {{
                    const geometry = feature.geometry;

                    if (geometry.type === "Polygon") {{
                        geometry.coordinates.forEach(ring => {{
                            ring.forEach(coord => {{
                                const lonValue = coord[0];
                                const latValue = coord[1];

                                if (lonValue < minLon) minLon = lonValue;
                                if (lonValue > maxLon) maxLon = lonValue;
                                if (latValue < minLat) minLat = latValue;
                                if (latValue > maxLat) maxLat = latValue;
                            }});
                        }});
                    }}

                    if (geometry.type === "MultiPolygon") {{
                        geometry.coordinates.forEach(polygon => {{
                            polygon.forEach(ring => {{
                                ring.forEach(coord => {{
                                    const lonValue = coord[0];
                                    const latValue = coord[1];

                                    if (lonValue < minLon) minLon = lonValue;
                                    if (lonValue > maxLon) maxLon = lonValue;
                                    if (latValue < minLat) minLat = latValue;
                                    if (latValue > maxLat) maxLat = latValue;
                                }});
                            }});
                        }});
                    }}
                }});

                return {{ minLon, maxLon, minLat, maxLat }};
            }}

            function drawGeoJson(geojson) {{
                const width = 500;
                const height = 760;
                const bounds = calcBounds(geojson);

                geojson.features.forEach(feature => {{
                    const geometry = feature.geometry;

                    if (geometry.type === "Polygon") {{
                        geometry.coordinates.forEach(ring => {{
                            const projectedRing = projectRing(ring, bounds, width, height);
                            const path = document.createElementNS("http://www.w3.org/2000/svg", "path");
                            path.setAttribute("d", ringToPath(projectedRing));
                            path.setAttribute("class", "region");
                            svg.appendChild(path);
                        }});
                    }}

                    if (geometry.type === "MultiPolygon") {{
                        geometry.coordinates.forEach(polygon => {{
                            polygon.forEach(ring => {{
                                const projectedRing = projectRing(ring, bounds, width, height);
                                const path = document.createElementNS("http://www.w3.org/2000/svg", "path");
                                path.setAttribute("d", ringToPath(projectedRing));
                                path.setAttribute("class", "region");
                                svg.appendChild(path);
                            }});
                        }});
                    }}
                }});
            }}

            fetch("/static/geo.json")
                .then(response => response.json())
                .then(geojson => {{
                    drawGeoJson(geojson);
                    drawMarkers();
                }})
                .catch(error => {{
                    detailBox.innerHTML = `
                        <b>오류</b><br>
                        geo.json 로드 실패<br>
                        static/geo.json 경로를 확인해야 합니다.
                    `;
                    console.error(error);
                }});
        </script>
    </body>
    </html>
    """