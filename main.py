import tkinter as tk
import sqlite3 as sql

root = tk.Tk()

label = tk.Label(root, text="Jasper County Animal Shelter")
label.pack()

class Animal:
    def __init__(self, name, weight, color, age):
        self.name = name
        self.weight = weight
        self.color = color
        self.age = age
    def Add_Animal(Animal):
        pass
    def Remove_Animal(Animal):
        pass

class Dog(Animal):
    def __init__(self, name, weight, color, age, temper, coat_length, breed):
        super().__init__(name, weight, color, age)
        self.temper = temper
        self.coat_length = coat_length
        self.breed = breed

class Cat(Animal):
    def __init__(self, name, weight, color, age, temper, coat_length, breed):
        super().__init__(name, weight, color, age)
        self.temper = temper
        self.coat_length = coat_length
        self.breed = breed

class Other(Animal):
    def __init__(self, name, weight, color, age, species):
        super().__init__(name, weight, color, age)
        self.species = species

def Food(animal_info):
    pass
    #should return food info based on input from user

if __name__ == "__main__":
    pass
    

root.mainloop()