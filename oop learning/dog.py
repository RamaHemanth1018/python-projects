class Dog:
    def __init__(self, name, breed, owner):
        self.name = name
        self.breed = breed
        self.owner = owner

    def bark(self):
        print("wooof, woof, woooof")

class Owner:
    def __init__(self, name, address, phone_number):
        self.name = name
        self.address = address
        self.phone_number = phone_number


owner1 = Owner("hemanth", "hyderabd", "12345-67890")
owner2 = Owner("ameer", "gachibowli", "99876-54321")
dog1 = Dog("gibby", "german shepard", owner1)
dog2 = Dog("valkari", "husky", owner2)

print(dog1.name)