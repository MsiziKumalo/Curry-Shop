# My first OOP project - Curry Shop
# I am learning Encapsulation, Inheritance, Polymorphism

class Curry:
    def __init__(self, name, spice_level):
        self.name = name
        self.spice_level = spice_level
        self.__secret_salt = "a pinch of secret salt"  # Encapsulation - private

    def cook(self):
        return f"Cooking {self.name} - spice level {self.spice_level}"

    def secret_recipe(self):
        return f"The secret is {self.__secret_salt}"

# Inheritance - ChickenCurry inherits from Curry
class ChickenCurry(Curry):
    def __init__(self, spice_level):
        super().__init__("Chicken Curry", spice_level)

    def cook(self):
        return "Cooking Chicken Curry with dumplings - my favourite!"

# Polymorphism - different dumplings cook differently
class Dumpling:
    def cook(self):
        return "Cooking a dumpling"

class SteamedDumpling(Dumpling):
    def cook(self):
        return "Steaming the dumpling softly"

class FriedDumpling(Dumpling):
    def cook(self):
        return "Frying the dumpling until crispy"

# Testing my code
my_curry = ChickenCurry("hot")
print(my_curry.cook())
print(my_curry.secret_recipe())

for dumpling in [SteamedDumpling(), FriedDumpling()]:
    print(dumpling.cook())

print("Done! Made by Msizi")
