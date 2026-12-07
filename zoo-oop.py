class Animal():
    zoo_name = "md zoo"
    def __init__(self, name, species, age, sound):
        self.name = name
        self.species = species
        self.age = age
        self.sound = sound
    def __str__(self):
        r = f"{self.name} is a {self.species}. it is {self.age} and it's sound is {self.sound}"
        return r
    def make_sound(self):
        return self.sound
    def info(self):
        print(f"{self.name} is a {self.species}. it is {self.age} and it's sound is {self.sound}. it is in {self.zoo_name}")

class Bird(Animal):
    def __init__(self, name, species, age, wing_span):
        Animal.__init__(self, name, species, age, "tweet")
        self.wing = wing_span

    def make_sound(self):
        return "tweet"
    def info(self):
        print(f"{self.name} is a {self.species}. it is {self.age} and it's sound is {self.make_sound()}.it's wing span is {self.wing}. it is in {self.zoo_name}")


new_animal = Animal("Simba", "lion", 8, "hhhh")
new_bird = Bird("tweety", "raven", 2,  "20cm")
new_animal.info()
new_bird.info()
for a in [new_animal,new_bird]:
    print(a.make_sound())