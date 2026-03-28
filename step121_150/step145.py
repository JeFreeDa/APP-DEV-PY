from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get("/", response_class=HTMLResponse)
def home():
    return """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="utf-8">
    <title>step145</title>
    <script src="https://unpkg.com/react@18/umd/react.development.js"></script>
    <script src="https://unpkg.com/react-dom@18/umd/react-dom.development.js"></script>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f4f6f8;
            margin: 0;
            padding: 30px;
        }

        .wrap {
            max-width: 1100px;
            margin: 0 auto;
        }

        .title {
            margin-bottom: 24px;
        }

        .cardGrid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 16px;
            margin-bottom: 24px;
        }

        .card {
            background: white;
            border-radius: 12px;
            padding: 20px;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
        }

        .label {
            font-size: 14px;
            color: #666666;
            margin-bottom: 8px;
        }

        .value {
            font-size: 28px;
            font-weight: bold;
        }

        .sectionGrid {
            display: grid;
            grid-template-columns: 2fr 1fr;
            gap: 16px;
        }

        .listItem {
            padding: 12px 0;
            border-bottom: 1px solid #eeeeee;
        }

        .statusGood {
            color: green;
            font-weight: bold;
        }

        .statusWarn {
            color: #d97706;
            font-weight: bold;
        }

        .small {
            color: #777777;
            font-size: 14px;
        }
    </style>
</head>
<body>
    <div id="root"></div>

    <script>
        const e = React.createElement

        function StatCard(props) {
            return e("div", { className: "card" }, [
                e("div", { key: "label", className: "label" }, props.label),
                e("div", { key: "value", className: "value" }, props.value)
            ])
        }

        function RecentItem(props) {
            return e("div", { className: "listItem" }, [
                e("div", { key: "title" }, props.title),
                e("div", { key: "time", className: "small" }, props.time)
            ])
        }

        function App() {
            const stats = [
                { label: "오늘 방문자", value: "1,284" },
                { label: "신규 가입", value: "38" },
                { label: "API 호출", value: "12,940" },
                { label: "오류 건수", value: "3" }
            ]

            const recentLogs = [
                { title: "회원가입 요청 처리 완료", time: "방금 전" },
                { title: "대시보드 데이터 로딩", time: "3분 전" },
                { title: "관리자 로그인 성공", time: "10분 전" },
                { title: "보고서 다운로드", time: "18분 전" }
            ]

            return e("div", { className: "wrap" }, [
                e("div", { key: "title", className: "title" }, [
                    e("h1", { key: "h1" }, "145단계 인사이트 대시보드"),
                    e("p", { key: "p", className: "small" }, "React 기반 운영 화면 UI")
                ]),

                e("div", { key: "stats", className: "cardGrid" },
                    stats.map(function (item, index) {
                        return e(StatCard, {
                            key: index,
                            label: item.label,
                            value: item.value
                        })
                    })
                ),

                e("div", { key: "sections", className: "sectionGrid" }, [
                    e("div", { key: "left", className: "card" }, [
                        e("h2", { key: "title" }, "최근 활동"),
                        recentLogs.map(function (item, index) {
                            return e(RecentItem, {
                                key: index,
                                title: item.title,
                                time: item.time
                            })
                        })
                    ]),

                    e("div", { key: "right", className: "card" }, [
                        e("h2", { key: "title" }, "시스템 상태"),
                        e("p", { key: "api", className: "statusGood" }, "API 서버 정상"),
                        e("p", { key: "db", className: "statusGood" }, "DB 연결 정상"),
                        e("p", { key: "queue", className: "statusWarn" }, "배치 작업 대기 2건"),
                        e("p", { key: "desc", className: "small" }, "운영 핵심 상태를 한 화면에서 확인")
                    ])
                ])
            ])
        }

        const root = ReactDOM.createRoot(document.getElementById("root"))
        root.render(e(App))
    </script>
</body>
</html>
"""