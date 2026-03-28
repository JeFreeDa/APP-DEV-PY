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
    <title>step144</title>
    <script src="https://unpkg.com/react@18/umd/react.development.js"></script>
    <script src="https://unpkg.com/react-dom@18/umd/react-dom.development.js"></script>
    <style>
        body {
            font-family: Arial, sans-serif;
            padding: 30px;
        }

        nav {
            margin-bottom: 20px;
        }

        nav a {
            margin-right: 12px;
            text-decoration: none;
            color: blue;
            font-weight: bold;
            cursor: pointer;
        }

        .box {
            border: 1px solid #cccccc;
            padding: 20px;
            width: 420px;
        }
    </style>
</head>
<body>
    <div id="root"></div>

    <script>
        const e = React.createElement

        function getCurrentPath() {
            const hashValue = window.location.hash || "#/"
            return hashValue.replace("#", "")
        }

        function navigate(pathValue) {
            window.location.hash = pathValue
        }

        function HomePage() {
            return e("div", { className: "box" }, [
                e("h2", { key: "h2" }, "홈 화면"),
                e("p", { key: "p" }, "여기는 메인 페이지입니다.")
            ])
        }

        function AboutPage() {
            return e("div", { className: "box" }, [
                e("h2", { key: "h2" }, "소개 화면"),
                e("p", { key: "p" }, "여기는 서비스 소개 페이지입니다.")
            ])
        }

        function ContactPage() {
            return e("div", { className: "box" }, [
                e("h2", { key: "h2" }, "연락처 화면"),
                e("p", { key: "p" }, "여기는 연락처 페이지입니다.")
            ])
        }

        function App() {
            const pathState = React.useState(getCurrentPath())
            const currentPath = pathState[0]
            const setCurrentPath = pathState[1]

            React.useEffect(function () {
                function onHashChange() {
                    setCurrentPath(getCurrentPath())
                }

                window.addEventListener("hashchange", onHashChange)
                return function () {
                    window.removeEventListener("hashchange", onHashChange)
                }
            }, [])

            let pageElement

            if (currentPath === "/about") {
                pageElement = e(AboutPage)
            } else if (currentPath === "/contact") {
                pageElement = e(ContactPage)
            } else {
                pageElement = e(HomePage)
            }

            return e("div", null, [
                e("h1", { key: "title" }, "144단계 SPA 라우팅"),
                e("nav", { key: "nav" }, [
                    e("a", {
                        key: "home",
                        onClick: function () { navigate("/") }
                    }, "홈"),
                    e("a", {
                        key: "about",
                        onClick: function () { navigate("/about") }
                    }, "소개"),
                    e("a", {
                        key: "contact",
                        onClick: function () { navigate("/contact") }
                    }, "연락처")
                ]),
                e("div", { key: "page" }, pageElement)
            ])
        }

        const root = ReactDOM.createRoot(document.getElementById("root"))
        root.render(e(App))
    </script>
</body>
</html>
"""