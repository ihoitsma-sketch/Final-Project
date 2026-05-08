import sqlite3 as sql
import tkinter as tk
from tkinter import ttk, messagebox

# Database 

def setup_database():
    connection = sql.connect("animals.db")
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS animals (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            type        TEXT,
            name        TEXT,
            weight      REAL,
            color       TEXT,
            age         INTEGER,
            breed       TEXT,
            temperament TEXT,
            coat_length TEXT,
            species     TEXT,
            food        TEXT
        )
    """)
    connection.commit()
    return connection

# Animal classes 

class Animal:
    def __init__(self, name, weight, color, age):
        self.name = name
        self.weight = weight
        self.color = color
        self.age = age

    def remove_from_database(self, connection):
        cursor = connection.cursor()
        cursor.execute("DELETE FROM animals WHERE name = ?", (self.name,))
        connection.commit()


class Dog(Animal):
    def __init__(self, name, weight, color, age, temperament, coat_length, breed):
        super().__init__(name, weight, color, age)
        self.temperament = temperament
        self.coat_length = coat_length
        self.breed = breed

    def add_to_database(self, connection):
        food_suggestion = get_food_suggestion("dog", self.weight, self.age)
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO animals (type, name, weight, color, age, breed, temperament, coat_length, food)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, ("Dog", self.name, self.weight, self.color, self.age,
              self.breed, self.temperament, self.coat_length, food_suggestion))
        connection.commit()
        return food_suggestion


class Cat(Animal):
    def __init__(self, name, weight, color, age, temperament, coat_length, breed):
        super().__init__(name, weight, color, age)
        self.temperament = temperament
        self.coat_length = coat_length
        self.breed = breed

    def add_to_database(self, connection):
        food_suggestion = get_food_suggestion("cat", self.weight, self.age)
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO animals (type, name, weight, color, age, breed, temperament, coat_length, food)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, ("Cat", self.name, self.weight, self.color, self.age,
              self.breed, self.temperament, self.coat_length, food_suggestion))
        connection.commit()
        return food_suggestion


class Other(Animal):
    def __init__(self, name, weight, color, age, species):
        super().__init__(name, weight, color, age)
        self.species = species

    def add_to_database(self, connection):
        food_suggestion = get_food_suggestion("other", self.weight, self.age)
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO animals (type, name, weight, color, age, species, food)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, ("Other", self.name, self.weight, self.color, self.age,
              self.species, food_suggestion))
        connection.commit()
        return food_suggestion


def get_food_suggestion(animal_type, weight, age):
    if animal_type == "dog":
        if age < 1:
            return "Puppy kibble, 3 times a day"
        elif weight < 10:
            return f"Small-breed kibble, about 0.5-1.25 cups per day"
        else:
            return f"Adult dog kibble, about {round(weight * 0.075, 1)} cups per day"
    elif animal_type == "cat":
        if age < 1:
            return "Kitten wet food, 3 times a day"
        else:
            return "Adult cat kibble and wet food, twice a day"
    else:
        return "Check with a vet for a species-appropriate diet"

# GUI

class AnimalApp:
    def __init__(self, root, connection):
        self.root = root
        self.connection = connection
        self.root.title("Jasper County Animal Shelter")

        self.build_main_window()

    # Main window 

    def build_main_window(self):
        tk.Label(self.root, text="Jasper County Animal Shelter", font=("Arial", 16)).pack(pady=10)

        tk.Button(self.root, text="Add a new animal",  width=25, command=self.open_add_window).pack(pady=5)
        tk.Button(self.root, text="View all animals",  width=25, command=self.open_view_window).pack(pady=5)
        tk.Button(self.root, text="Remove an animal",  width=25, command=self.open_remove_window).pack(pady=5)
        tk.Button(self.root, text="Quit",              width=25, command=self.root.quit).pack(pady=5)

    # Add animal window

    def open_add_window(self):
        win = tk.Toplevel(self.root)
        win.title("Add a new animal")

        # Animal type dropdown
        tk.Label(win, text="Animal type:").grid(row=0, column=0, sticky="w", padx=10, pady=5)
        animal_type = tk.StringVar(value="Dog")
        type_menu = ttk.Combobox(win, textvariable=animal_type, values=["Dog", "Cat", "Other"], state="readonly")
        type_menu.grid(row=0, column=1, padx=10, pady=5)

        # Common fields
        fields = {}
        common = [("Name", "name"), ("Weight (lbs)", "weight"), ("Color", "color"), ("Age (years)", "age")]
        for i, (label, key) in enumerate(common, start=1):
            tk.Label(win, text=label + ":").grid(row=i, column=0, sticky="w", padx=10, pady=3)
            entry = tk.Entry(win)
            entry.grid(row=i, column=1, padx=10, pady=3)
            fields[key] = entry

        # Extra fields (shown/hidden based on type)
        extra_labels = {}
        extra_fields = {}
        extras = [("Temperament", "temperament"), ("Coat length", "coat_length"), ("Breed", "breed"), ("Species", "species")]
        for i, (label, key) in enumerate(extras, start=5):
            lbl = tk.Label(win, text=label + ":")
            lbl.grid(row=i, column=0, sticky="w", padx=10, pady=3)
            entry = tk.Entry(win)
            entry.grid(row=i, column=1, padx=10, pady=3)
            extra_labels[key] = lbl
            extra_fields[key] = entry

        def update_extra_fields():
            selected = animal_type.get()
            # Show/hide fields depending on type
            dog_cat_keys = ["temperament", "coat_length", "breed"]
            other_keys   = ["species"]
            for key in dog_cat_keys:
                if selected in ("Dog", "Cat"):
                    extra_labels[key].grid()
                    extra_fields[key].grid()
                else:
                    extra_labels[key].grid_remove()
                    extra_fields[key].grid_remove()
            for key in other_keys:
                if selected == "Other":
                    extra_labels[key].grid()
                    extra_fields[key].grid()
                else:
                    extra_labels[key].grid_remove()
                    extra_fields[key].grid_remove()

        animal_type.trace_add("w", update_extra_fields)
        update_extra_fields()  # set initial state

        def submit():
            try:
                name   = fields["name"].get().strip()
                weight = float(fields["weight"].get().strip())
                color  = fields["color"].get().strip()
                age    = int(fields["age"].get().strip())
                if not name:
                    raise ValueError("Name cannot be empty.")
            except ValueError as e:
                messagebox.showerror("Invalid input", str(e))
                return

            selected = animal_type.get()

            if selected == "Dog":
                animal = Dog(name, weight, color, age,
                             extra_fields["temperament"].get().strip(),
                             extra_fields["coat_length"].get().strip(),
                             extra_fields["breed"].get().strip())
            elif selected == "Cat":
                animal = Cat(name, weight, color, age,
                             extra_fields["temperament"].get().strip(),
                             extra_fields["coat_length"].get().strip(),
                             extra_fields["breed"].get().strip())
            else:
                animal = Other(name, weight, color, age,
                               extra_fields["species"].get().strip())

            food = animal.add_to_database(self.connection)
            messagebox.showinfo("Added!", f"{name} has been added!\n\nSuggested feeding:\n{food}")
            win.destroy()

        tk.Button(win, text="Add animal", command=submit).grid(row=9, column=0, columnspan=2, pady=10)

    # View animals window 

    def open_view_window(self):
        win = tk.Toplevel(self.root)
        win.title("All animals")

        columns = ("ID", "Type", "Name", "Age", "Weight (lbs)", "Feeding Info")
        tree = ttk.Treeview(win, columns=columns, show="headings")
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120)
        tree.pack(fill="both", expand=True, padx=10, pady=10)

        cursor = self.connection.cursor()
        rows = cursor.execute("SELECT id, type, name, age, weight, food FROM animals").fetchall()
        if not rows:
            tk.Label(win, text="No animals in the database yet.").pack(pady=10)
        for row in rows:
            tree.insert("", "end", values=row)

    # Remove animal window 

    def open_remove_window(self):
        win = tk.Toplevel(self.root)
        win.title("Remove an animal")

        tk.Label(win, text="Enter the animal's name:").pack(pady=10)
        name_entry = tk.Entry(win)
        name_entry.pack(pady=5)

        def submit():
            name = name_entry.get().strip()
            if not name:
                messagebox.showerror("Error", "Please enter a name.")
                return
            confirmed = messagebox.askyesno("Confirm", f"Are you sure you want to remove '{name}'?")
            if confirmed:
                Animal(name, 0, "", 0).remove_from_database(self.connection)
                messagebox.showinfo("Removed", f"{name} has been removed.")
                win.destroy()

        tk.Button(win, text="Remove", command=submit).pack(pady=10)

# Main 

if __name__ == "__main__":
    connection = setup_database()
    root = tk.Tk()
    app = AnimalApp(root, connection)
    root.mainloop()
    connection.close()