class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def woof(self):
        print(f"{self.name} said woof!")

d1 = Dog("Yuki", 1)
d1.woof()