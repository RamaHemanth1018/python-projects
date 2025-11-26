class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greetings(self):
        print(f"Hello i am {self.name} and i am {self.age} Pleased to meet You!")

person = Person("hemanth", "26")
print(person.greetings())





