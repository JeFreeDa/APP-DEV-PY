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
    <title>step147</title>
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
            max-width: 900px;
            margin: 0 auto;
        }

        .title {
            margin-bottom: 24px;
        }

        .grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
        }

        .card {
            background: white;
            border-radius: 12px;
            padding: 20px;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
        }

        .value {
            font-size: 36px;
            font-weight: bold;
            margin: 16px 0;
        }

        .buttonRow {
            display: flex;
            gap: 10px;
            margin-top: 16px;
        }

        button {
            padding: 10px 14px;
            border: none;
            border-radius: 8px;
            background: #2563eb;
            color: white;
            cursor: pointer;
        }

        .small {
            color: #666666;
            font-size: 14px;
        }
    </style>
</head>
<body>
    <div id="root"></div>

    <script>
        const e = React.createElement

        const CountContext = React.createContext(null)

        function CountProvider(props) {
            const countState = React.useState(0)
            const countValue = countState[0]
            const setCountValue = countState[1]

            function increaseCount() {
                setCountValue(function (prevCount) {
                    return prevCount + 1
                })
            }

            function decreaseCount() {
                setCountValue(function (prevCount) {
                    return prevCount - 1
                })
            }

            function resetCount() {
                setCountValue(0)
            }

            return e(
                CountContext.Provider,
                {
                    value: {
                        countValue: countValue,
                        increaseCount: increaseCount,
                        decreaseCount: decreaseCount,
                        resetCount: resetCount
                    }
                },
                props.children
            )
        }

        function HeaderCard() {
            const countStore = React.useContext(CountContext)

            return e("div", { className: "card" }, [
                e("h2", { key: "title" }, "상단 요약 카드"),
                e("p", { key: "desc", className: "small" }, "전역 상태에 있는 현재 카운트"),
                e("div", { key: "value", className: "value" }, countStore.countValue)
            ])
        }

        function ControlCard() {
            const countStore = React.useContext(CountContext)

            return e("div", { className: "card" }, [
                e("h2", { key: "title" }, "조작 카드"),
                e("p", { key: "desc", className: "small" }, "버튼을 누르면 모든 컴포넌트 값이 같이 바뀜"),
                e("div", { key: "value", className: "value" }, countStore.countValue),
                e("div", { key: "buttons", className: "buttonRow" }, [
                    e("button", {
                        key: "plus",
                        onClick: countStore.increaseCount
                    }, "+1"),
                    e("button", {
                        key: "minus",
                        onClick: countStore.decreaseCount
                    }, "-1"),
                    e("button", {
                        key: "reset",
                        onClick: countStore.resetCount
                    }, "초기화")
                ])
            ])
        }

        function FooterCard() {
            const countStore = React.useContext(CountContext)

            return e("div", { className: "card", style: { marginTop: "20px" } }, [
                e("h2", { key: "title" }, "하단 상태 카드"),
                e("p", { key: "desc", className: "small" }, "다른 위치의 컴포넌트도 같은 상태를 공유"),
                e("div", { key: "value", className: "value" }, countStore.countValue)
            ])
        }

        function Dashboard() {
            return e("div", { className: "wrap" }, [
                e("div", { key: "title", className: "title" }, [
                    e("h1", { key: "h1" }, "147단계 전역 상태 관리"),
                    e("p", { key: "p", className: "small" }, "한 군데 상태를 여러 컴포넌트가 함께 사용")
                ]),
                e("div", { key: "grid", className: "grid" }, [
                    e(HeaderCard, { key: "headerCard" }),
                    e(ControlCard, { key: "controlCard" })
                ]),
                e(FooterCard, { key: "footerCard" })
            ])
        }

        function App() {
            return e(
                CountProvider,
                null,
                e(Dashboard)
            )
        }

        const root = ReactDOM.createRoot(document.getElementById("root"))
        root.render(e(App))
    </script>
</body>
</html>
"""