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
    <title>step148</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script src="https://unpkg.com/react@18/umd/react.development.js"></script>
    <script src="https://unpkg.com/react-dom@18/umd/react-dom.development.js"></script>
</head>
<body class="bg-slate-100">
    <div id="root"></div>

    <script>
        const e = React.createElement

        function SummaryCard(props) {
            return e("div", { className: "bg-white rounded-xl shadow p-5" }, [
                e("div", { key: "label", className: "text-sm text-slate-500 mb-2" }, props.label),
                e("div", { key: "value", className: "text-3xl font-bold text-slate-800" }, props.value)
            ])
        }

        function App() {
            const formState = React.useState({
                memberName: "",
                emailAddress: "",
                userRole: "USER"
            })

            const formData = formState[0]
            const setFormData = formState[1]

            function changeField(eventObject) {
                const fieldName = eventObject.target.name
                const fieldValue = eventObject.target.value

                setFormData(function (prevData) {
                    return Object.assign({}, prevData, {
                        [fieldName]: fieldValue
                    })
                })
            }

            return e("div", { className: "max-w-6xl mx-auto p-8" }, [
                e("div", { key: "header", className: "mb-8" }, [
                    e("h1", { key: "title", className: "text-3xl font-bold text-slate-800 mb-2" }, "148단계 UI 라이브러리 적용"),
                    e("p", { key: "desc", className: "text-slate-500" }, "Tailwind 기반 대시보드 + 폼 UI")
                ]),

                e("div", {
                    key: "stats",
                    className: "grid grid-cols-1 md:grid-cols-3 gap-4 mb-8"
                }, [
                    e(SummaryCard, { key: "card1", label: "오늘 방문자", value: "1,284" }),
                    e(SummaryCard, { key: "card2", label: "신규 가입", value: "38" }),
                    e(SummaryCard, { key: "card3", label: "오류 건수", value: "3" })
                ]),

                e("div", {
                    key: "content",
                    className: "grid grid-cols-1 md:grid-cols-2 gap-6"
                }, [
                    e("div", { key: "formCard", className: "bg-white rounded-xl shadow p-6" }, [
                        e("h2", { key: "title", className: "text-xl font-semibold mb-4 text-slate-800" }, "입력 폼"),

                        e("div", { key: "nameWrap", className: "mb-4" }, [
                            e("label", {
                                key: "label",
                                htmlFor: "memberName",
                                className: "block text-sm font-medium text-slate-700 mb-1"
                            }, "이름"),
                            e("input", {
                                key: "input",
                                id: "memberName",
                                name: "memberName",
                                value: formData.memberName,
                                onChange: changeField,
                                placeholder: "이름 입력",
                                className: "w-full border border-slate-300 rounded-lg px-3 py-2"
                            })
                        ]),

                        e("div", { key: "emailWrap", className: "mb-4" }, [
                            e("label", {
                                key: "label",
                                htmlFor: "emailAddress",
                                className: "block text-sm font-medium text-slate-700 mb-1"
                            }, "이메일"),
                            e("input", {
                                key: "input",
                                id: "emailAddress",
                                name: "emailAddress",
                                value: formData.emailAddress,
                                onChange: changeField,
                                placeholder: "이메일 입력",
                                className: "w-full border border-slate-300 rounded-lg px-3 py-2"
                            })
                        ]),

                        e("div", { key: "roleWrap", className: "mb-4" }, [
                            e("label", {
                                key: "label",
                                htmlFor: "userRole",
                                className: "block text-sm font-medium text-slate-700 mb-1"
                            }, "역할"),
                            e("select", {
                                key: "select",
                                id: "userRole",
                                name: "userRole",
                                value: formData.userRole,
                                onChange: changeField,
                                className: "w-full border border-slate-300 rounded-lg px-3 py-2"
                            }, [
                                e("option", { key: "user", value: "USER" }, "USER"),
                                e("option", { key: "admin", value: "ADMIN" }, "ADMIN"),
                                e("option", { key: "manager", value: "MANAGER" }, "MANAGER")
                            ])
                        ]),

                        e("button", {
                            key: "button",
                            className: "bg-blue-600 hover:bg-blue-700 text-white font-semibold px-4 py-2 rounded-lg"
                        }, "저장")
                    ]),

                    e("div", { key: "previewCard", className: "bg-white rounded-xl shadow p-6" }, [
                        e("h2", { key: "title", className: "text-xl font-semibold mb-4 text-slate-800" }, "실시간 미리보기"),

                        e("div", { key: "nameRow", className: "mb-3 pb-3 border-b border-slate-200" }, [
                            e("div", { key: "label", className: "text-sm text-slate-500" }, "이름"),
                            e("div", { key: "value", className: "text-lg font-medium text-slate-800" }, formData.memberName || "-")
                        ]),

                        e("div", { key: "emailRow", className: "mb-3 pb-3 border-b border-slate-200" }, [
                            e("div", { key: "label", className: "text-sm text-slate-500" }, "이메일"),
                            e("div", { key: "value", className: "text-lg font-medium text-slate-800" }, formData.emailAddress || "-")
                        ]),

                        e("div", { key: "roleRow", className: "mb-3 pb-3 border-b border-slate-200" }, [
                            e("div", { key: "label", className: "text-sm text-slate-500" }, "역할"),
                            e("div", { key: "value", className: "text-lg font-medium text-slate-800" }, formData.userRole || "-")
                        ]),

                        e("div", { key: "statusBox", className: "mt-6 p-4 rounded-lg bg-slate-50 border border-slate-200" }, [
                            e("div", { key: "label", className: "text-sm text-slate-500 mb-1" }, "UI 라이브러리 적용 효과"),
                            e("div", { key: "value", className: "text-slate-800" }, "카드, 버튼, 입력창을 더 빠르고 정돈되게 구성 가능")
                        ])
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