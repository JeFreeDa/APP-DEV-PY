from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get("/api/hello")
def hello():
    return {"message": "Hello Billionaire"}


@app.get("/", response_class=HTMLResponse)
def home():
    return """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Step141</title>
    <script src="https://unpkg.com/react@18/umd/react.development.js"></script>
    <script src="https://unpkg.com/react-dom@18/umd/react-dom.development.js"></script>
    <script src="https://unpkg.com/babel-standalone@6/babel.min.js"></script>
</head>
<body>

<div id="root"></div>

<script type="text/babel">

function App() {

    const [message, setMessage] = React.useState("")

    const callApi = async () => {
        const response = await fetch("/api/hello")
        const data = await response.json()
        setMessage(data.message)
    }

    return (
        <div>
            <h1>141단계 React + FastAPI</h1>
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