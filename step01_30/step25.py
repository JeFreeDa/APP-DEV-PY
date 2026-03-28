# step25.py

class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age


user1 = Person("김종혁", 30)
user2 = Person("이영희", 25)

print("이름:", user1.name, "나이:", user1.age)
print("이름:", user2.name, "나이:", user2.age)