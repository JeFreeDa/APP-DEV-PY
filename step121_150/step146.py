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
    <title>step146</title>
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

        .field {
            margin-bottom: 16px;
        }

        .field label {
            display: block;
            margin-bottom: 6px;
            font-weight: bold;
        }

        .field input,
        .field select,
        .field textarea {
            width: 100%;
            padding: 10px;
            border: 1px solid #cccccc;
            border-radius: 8px;
            box-sizing: border-box;
            font-size: 14px;
        }

        .field textarea {
            min-height: 120px;
            resize: vertical;
        }

        .small {
            color: #666666;
            font-size: 14px;
        }

        .previewItem {
            margin-bottom: 12px;
            padding-bottom: 12px;
            border-bottom: 1px solid #eeeeee;
        }
    </style>
</head>
<body>
    <div id="root"></div>

    <script>
        const e = React.createElement

        function App() {
            const formState = React.useState({
                memberName: "",
                emailAddress: "",
                userRole: "USER",
                introText: ""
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

            return e("div", { className: "wrap" }, [
                e("div", { key: "title", className: "title" }, [
                    e("h1", { key: "h1" }, "146단계 React 폼 처리"),
                    e("p", { key: "p", className: "small" }, "여러 입력값을 React state로 실시간 관리")
                ]),

                e("div", { key: "grid", className: "grid" }, [
                    e("div", { key: "left", className: "card" }, [
                        e("h2", { key: "title" }, "입력 폼"),

                        e("div", { key: "nameField", className: "field" }, [
                            e("label", { key: "label", htmlFor: "memberName" }, "이름"),
                            e("input", {
                                key: "input",
                                id: "memberName",
                                name: "memberName",
                                value: formData.memberName,
                                onChange: changeField,
                                placeholder: "이름 입력"
                            })
                        ]),

                        e("div", { key: "emailField", className: "field" }, [
                            e("label", { key: "label", htmlFor: "emailAddress" }, "이메일"),
                            e("input", {
                                key: "input",
                                id: "emailAddress",
                                name: "emailAddress",
                                value: formData.emailAddress,
                                onChange: changeField,
                                placeholder: "이메일 입력"
                            })
                        ]),

                        e("div", { key: "roleField", className: "field" }, [
                            e("label", { key: "label", htmlFor: "userRole" }, "역할"),
                            e("select", {
                                key: "select",
                                id: "userRole",
                                name: "userRole",
                                value: formData.userRole,
                                onChange: changeField
                            }, [
                                e("option", { key: "user", value: "USER" }, "USER"),
                                e("option", { key: "admin", value: "ADMIN" }, "ADMIN"),
                                e("option", { key: "manager", value: "MANAGER" }, "MANAGER")
                            ])
                        ]),

                        e("div", { key: "introField", className: "field" }, [
                            e("label", { key: "label", htmlFor: "introText" }, "자기소개"),
                            e("textarea", {
                                key: "textarea",
                                id: "introText",
                                name: "introText",
                                value: formData.introText,
                                onChange: changeField,
                                placeholder: "자기소개 입력"
                            })
                        ])
                    ]),

                    e("div", { key: "right", className: "card" }, [
                        e("h2", { key: "title" }, "실시간 미리보기"),

                        e("div", { key: "namePreview", className: "previewItem" }, [
                            e("strong", { key: "label" }, "이름: "),
                            e("span", { key: "value" }, formData.memberName || "-")
                        ]),

                        e("div", { key: "emailPreview", className: "previewItem" }, [
                            e("strong", { key: "label" }, "이메일: "),
                            e("span", { key: "value" }, formData.emailAddress || "-")
                        ]),

                        e("div", { key: "rolePreview", className: "previewItem" }, [
                            e("strong", { key: "label" }, "역할: "),
                            e("span", { key: "value" }, formData.userRole || "-")
                        ]),

                        e("div", { key: "introPreview", className: "previewItem" }, [
                            e("strong", { key: "label" }, "자기소개: "),
                            e("span", { key: "value" }, formData.introText || "-")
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