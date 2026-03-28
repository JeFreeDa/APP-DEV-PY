from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get("/api/hello")
def hello():
    return {"message": "Hello Billionaire from Axios"}


@app.get("/", response_class=HTMLResponse)
def home():
    return """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="utf-8">
    <title>step142</title>
    <script src="https://unpkg.com/react@18/umd/react.development.js"></script>
    <script src="https://unpkg.com/react-dom@18/umd/react-dom.development.js"></script>
    <script src="https://unpkg.com/axios/dist/axios.min.js"></script>
    <script src="https://unpkg.com/babel-standalone@6/babel.min.js"></script>
</head>
<body>
    <div id="root"></div>

    <script type="text/babel">
        function App() {
            const [message, setMessage] = React.useState("")

            const callApi = async () => {
                try {
                    const response = await axios.get("/api/hello")
                    setMessage(response.data.message)
                } catch (error) {
                    setMessage("API 호출 실패")
                    console.error(error)
                }
            }

            return (
                <div>
                    <h1>142단계 React + Axios</h1>
                    <button onClick={callApi}>Axios 호출</button>
                    <h2>{message}</h2>
                </div>
            )
        }

        ReactDOM.createRoot(document.getElementById("root")).render(<App />)
    </script>
</body>
</html>
"""