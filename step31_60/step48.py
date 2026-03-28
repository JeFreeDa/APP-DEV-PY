import json

portfolio = [
    {
        "title": "로또 생성기",
        "tech": ["Python", "random"],
        "level": "기초"
    },
    {
        "title": "메모장 앱",
        "tech": ["Python", "파일입출력"],
        "level": "기초"
    },
    {
        "title": "가계부 프로그램",
        "tech": ["Python", "리스트", "조건문"],
        "level": "중급"
    }
]

file = open("portfolio.json", "w", encoding="utf-8")
json.dump(portfolio, file, ensure_ascii=False, indent=4)
file.close()

print("포트폴리오 저장 완료")