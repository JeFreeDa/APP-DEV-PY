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
    <title>step149</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script src="https://unpkg.com/react@18/umd/react.development.js"></script>
    <script src="https://unpkg.com/react-dom@18/umd/react-dom.development.js"></script>
</head>
<body class="bg-slate-100">
<div id="root"></div>

<script>
const e = React.createElement

function Card(props){
    return e("div",{className:"bg-white rounded-xl shadow p-5"},[
        e("div",{key:"label",className:"text-sm text-slate-500"},props.label),
        e("div",{key:"value",className:"text-2xl font-bold mt-2"},props.value)
    ])
}

function App(){

    const stats = [
        {label:"오늘 방문자", value:"1,284"},
        {label:"신규 가입", value:"38"},
        {label:"API 호출", value:"12,940"},
        {label:"오류", value:"3"},
        {label:"활성 사용자", value:"482"},
        {label:"대기 작업", value:"7"}
    ]

    return e("div",{className:"max-w-7xl mx-auto p-6"},[

        e("h1",
        {className:"text-3xl font-bold mb-6"},
        "149단계 반응형 대시보드"),

        e("div",
        {
        className:
        "grid gap-4 " +
        "grid-cols-1 " +
        "sm:grid-cols-2 " +
        "lg:grid-cols-3"
        },
        stats.map((item,index)=>
            e(Card,{
                key:index,
                label:item.label,
                value:item.value
            })
        )),

        e("div",
        {className:"mt-8 bg-white rounded-xl shadow p-6"},
        [
            e("h2",
            {className:"text-xl font-semibold mb-3"},
            "반응형 설명"),

            e("p",
            {className:"text-slate-600"},
            "브라우저 폭을 줄이면 카드 개수가 자동으로 변경됩니다.")
        ])
    ])
}

ReactDOM.createRoot(document.getElementById("root")).render(e(App))
</script>

</body>
</html>
"""