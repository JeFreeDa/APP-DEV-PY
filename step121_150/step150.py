from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

app = FastAPI()

notice_list = [
    {"title": "FastAPI 서버 시작 완료", "writer": "system"},
    {"title": "React 대시보드 연결 완료", "writer": "admin"}
]


class NoticeCreateRequest(BaseModel):
    title: str
    writer: str


@app.get("/api/dashboard")
def get_dashboard():
    return {
        "visitorCount": 1284,
        "newUserCount": 38,
        "errorCount": 3,
        "noticeCount": len(notice_list)
    }


@app.get("/api/notices")
def get_notices():
    return notice_list


@app.post("/api/notices")
def create_notice(request_data: NoticeCreateRequest):
    new_notice = {
        "title": request_data.title,
        "writer": request_data.writer
    }
    notice_list.insert(0, new_notice)
    return {
        "message": "등록 완료",
        "item": new_notice
    }


@app.get("/", response_class=HTMLResponse)
def home():
    return """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="utf-8">
    <title>step150</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <script src="https://cdn.tailwindcss.com"></script>
    <script src="https://unpkg.com/react@18/umd/react.development.js"></script>
    <script src="https://unpkg.com/react-dom@18/umd/react-dom.development.js"></script>
    <script src="https://unpkg.com/axios/dist/axios.min.js"></script>
</head>
<body class="bg-slate-100">
<div id="root"></div>

<script>
const e = React.createElement

function StatCard(props) {
    return e("div", { className: "bg-white rounded-xl shadow p-5" }, [
        e("div", { key: "label", className: "text-sm text-slate-500 mb-2" }, props.label),
        e("div", { key: "value", className: "text-3xl font-bold text-slate-800" }, props.value)
    ])
}

function NoticeItem(props) {
    return e("div", { className: "border-b border-slate-200 py-3" }, [
        e("div", { key: "title", className: "font-semibold text-slate-800" }, props.title),
        e("div", { key: "writer", className: "text-sm text-slate-500 mt-1" }, "작성자: " + props.writer)
    ])
}

function App() {
    const dashboardState = React.useState({
        visitorCount: 0,
        newUserCount: 0,
        errorCount: 0,
        noticeCount: 0
    })
    const dashboardData = dashboardState[0]
    const setDashboardData = dashboardState[1]

    const noticeState = React.useState([])
    const noticeItems = noticeState[0]
    const setNoticeItems = noticeState[1]

    const formState = React.useState({
        noticeTitle: "",
        writerName: ""
    })
    const formData = formState[0]
    const setFormData = formState[1]

    const loadingState = React.useState(false)
    const isLoading = loadingState[0]
    const setIsLoading = loadingState[1]

    async function loadDashboard() {
        const response = await axios.get("/api/dashboard")
        setDashboardData(response.data)
    }

    async function loadNotices() {
        const response = await axios.get("/api/notices")
        setNoticeItems(response.data)
    }

    async function loadAll() {
        await loadDashboard()
        await loadNotices()
    }

    React.useEffect(function () {
        loadAll()
    }, [])

    function changeField(eventObject) {
        const fieldName = eventObject.target.name
        const fieldValue = eventObject.target.value

        setFormData(function (prevData) {
            return Object.assign({}, prevData, {
                [fieldName]: fieldValue
            })
        })
    }

    async function submitNotice() {
        if (!formData.noticeTitle.trim() || !formData.writerName.trim()) {
            alert("제목과 작성자를 입력하세요.")
            return
        }

        setIsLoading(true)

        try {
            await axios.post("/api/notices", {
                title: formData.noticeTitle,
                writer: formData.writerName
            })

            setFormData({
                noticeTitle: "",
                writerName: ""
            })

            await loadAll()
        } catch (error) {
            alert("등록 실패")
        } finally {
            setIsLoading(false)
        }
    }

    return e("div", { className: "max-w-7xl mx-auto p-6" }, [
        e("div", { key: "header", className: "mb-8" }, [
            e("h1", { key: "title", className: "text-3xl font-bold text-slate-800 mb-2" }, "150단계 시즌2 통합 앱"),
            e("p", { key: "desc", className: "text-slate-500" }, "React + FastAPI 미니 풀스택 MVP")
        ]),

        e("div", {
            key: "stats",
            className: "grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-8"
        }, [
            e(StatCard, { key: "card1", label: "오늘 방문자", value: dashboardData.visitorCount }),
            e(StatCard, { key: "card2", label: "신규 가입", value: dashboardData.newUserCount }),
            e(StatCard, { key: "card3", label: "오류 건수", value: dashboardData.errorCount }),
            e(StatCard, { key: "card4", label: "공지 개수", value: dashboardData.noticeCount })
        ]),

        e("div", {
            key: "content",
            className: "grid grid-cols-1 lg:grid-cols-2 gap-6"
        }, [
            e("div", { key: "left", className: "bg-white rounded-xl shadow p-6" }, [
                e("h2", { key: "title", className: "text-xl font-semibold mb-4 text-slate-800" }, "공지 등록"),

                e("div", { key: "titleWrap", className: "mb-4" }, [
                    e("label", {
                        key: "label",
                        htmlFor: "noticeTitle",
                        className: "block text-sm font-medium text-slate-700 mb-1"
                    }, "제목"),
                    e("input", {
                        key: "input",
                        id: "noticeTitle",
                        name: "noticeTitle",
                        value: formData.noticeTitle,
                        onChange: changeField,
                        placeholder: "공지 제목 입력",
                        className: "w-full border border-slate-300 rounded-lg px-3 py-2"
                    })
                ]),

                e("div", { key: "writerWrap", className: "mb-4" }, [
                    e("label", {
                        key: "label",
                        htmlFor: "writerName",
                        className: "block text-sm font-medium text-slate-700 mb-1"
                    }, "작성자"),
                    e("input", {
                        key: "input",
                        id: "writerName",
                        name: "writerName",
                        value: formData.writerName,
                        onChange: changeField,
                        placeholder: "작성자 이름 입력",
                        className: "w-full border border-slate-300 rounded-lg px-3 py-2"
                    })
                ]),

                e("button", {
                    key: "button",
                    onClick: submitNotice,
                    disabled: isLoading,
                    className: "bg-blue-600 hover:bg-blue-700 text-white font-semibold px-4 py-2 rounded-lg disabled:opacity-50"
                }, isLoading ? "등록 중..." : "공지 등록")
            ]),

            e("div", { key: "right", className: "bg-white rounded-xl shadow p-6" }, [
                e("h2", { key: "title", className: "text-xl font-semibold mb-4 text-slate-800" }, "공지 목록"),
                noticeItems.length === 0
                    ? e("p", { key: "empty", className: "text-slate-500" }, "등록된 공지가 없습니다.")
                    : e("div", { key: "list" },
                        noticeItems.map(function (item, index) {
                            return e(NoticeItem, {
                                key: index,
                                title: item.title,
                                writer: item.writer
                            })
                        })
                    )
            ])
        ])
    ])
}

ReactDOM.createRoot(document.getElementById("root")).render(e(App))
</script>
</body>
</html>
"""