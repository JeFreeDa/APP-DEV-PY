from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/message")
def get_message():
    return {"message": "CORS 통신 성공"}


@app.get("/", response_class=HTMLResponse)
def home():
    return """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>step143</title>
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
            const response = await axios.get("/api/message")
            setMessage(response.data.message)
        } catch (error) {
            setMessage("호출 실패")
        }
    }

    return (
        <div>
            <h1>143단계 CORS</h1>
            <button onClick={callApi}>API 호출</button>
            <h2>{message}</h2>
        </div>
    )
}

ReactDOM.createRoot(document.getElementById("root")).render(<App />)

</script>

</body>
</html>
"""