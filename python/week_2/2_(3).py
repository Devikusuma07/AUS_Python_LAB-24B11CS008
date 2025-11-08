class Animal:
    def make_sound(self):
        print("Some generic animal sounds")


class Dog(Animal):
    def __init__(self, name="Husky"):
        self.name = name

    def make_sound(self):
        print(f"{self.name} says Bow!")


class Cat(Animal):
    def __init__(self, name="Max"):
        self.name = name

    def make_sound(self):
        print(f"{self.name} says Meow!")


class Bird(Animal):
    def __init__(self, name="Perks"):
        self.name = name

    def make_sound(self):
        print(f"{self.name} says Tweet!")


a1 = [Dog(), Cat(), Bird()]
for a in a1:
    a.make_sound()
