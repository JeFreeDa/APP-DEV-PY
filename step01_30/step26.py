# step26.py

class Person:

    def __init__(self, name, phone):
        self.name = name
        self.phone = phone


address_list = []

address_list.append(Person("김종혁", "010-1111-2222"))
address_list.append(Person("이영희", "010-3333-4444"))
address_list.append(Person("박민수", "010-5555-6666"))


for person in address_list:
    print("이름:", person.name, "전화번호:", person.phone)