# step29.py

from abc import ABC, abstractmethod


class Person(ABC):

    @abstractmethod
    def introduce(self):
        pass


class NormalPerson(Person):
    def introduce(self):
        print("일반 회원입니다.")


class VIPPerson(Person):
    def introduce(self):
        print("VIP 회원입니다.")


user1 = NormalPerson()
user2 = VIPPerson()

user1.introduce()
user2.introduce()