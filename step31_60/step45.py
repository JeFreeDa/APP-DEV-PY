people = [
    {"name": "철수", "age": 25},
    {"name": "영희", "age": 20},
    {"name": "민수", "age": 30}
]

sorted_people = sorted(people, key=lambda x: x["age"])

print("나이순 정렬 결과")

for person in sorted_people:
    print(person["name"], person["age"])