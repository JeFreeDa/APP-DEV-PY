# step28.py

class Person:
    def introduce(self):
        print("저는 일반 회원입니다.")


class VIPPerson(Person):
    def introduce(self):
        print("저는 VIP 회원입니다.")


user1 = Person()
user2 = VIPPerson()

user1.introduce()
user2.introduce()