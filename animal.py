class Animal:
    def __init__(self, name, energy=100):
        self.__name = name
        self.__energy = energy

    def get_status(self):
        return f"Имя: {self.__name}, Энергия: {self.__energy}"

    def feed(self):
        self.__energy += 20

class Lion(Animal):
    def __init__(self, name):
        super().__init__(name)

    def make_sound(self):
        print("Ррррр!")


class Monkey(Animal):
    def __init__(self, name):
        super().__init__(name)

    def make_sound(self):
        print("У-а-а!")

lion = Lion("Симба")
monkey = Monkey("Чико")

zoo = [lion, monkey]

for animal in zoo:
    print(animal.get_status())
    animal.make_sound()
    animal.feed()
    print(f"После кормления -> {animal.get_status()}\n")