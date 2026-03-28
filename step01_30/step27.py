# step27.py

class Person:
    def __init__(self, name):
        self.name = name


class VIPPerson(Person):
    def __init__(self, name, level):
        super().__init__(name)
        self.level = level


user1 = Person("이영희")
user2 = VIPPerson("김종혁", "VIP")

print("일반 회원:", user1.name)
print("VIP 회원:", user2.name, "등급:", user2.level)