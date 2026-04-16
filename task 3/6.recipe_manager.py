'''
This program creates Dish and Cookbook classes
to manage a collection of dishes.
'''

class Dish:
    def __init__(self, dish_id, dish_name, ingredients, instructions):
        self.dish_id      = dish_id
        self.dish_name    = dish_name
        self.ingredients  = ingredients
        self.instructions = instructions

    def display(self):
        print(f"\nDish ID     : {self.dish_id}")
        print(f"Name        : {self.dish_name}")
        print(f"Ingredients : {self.ingredients}")
        print(f"Instructions: {self.instructions}")


class Cookbook:
    def __init__(self):
        self.dishes = []

    def add_dish(self, dish):
        self.dishes.append(dish)
        print(f"'{dish.dish_name}' added to cookbook.")

    def show_all(self):
        if not self.dishes:
            print("No dishes in cookbook.")
        for dish in self.dishes:
            dish.display()

#Taking user input
cookbook = Cookbook()
dish_id = input("Enter Dish ID: ")
name = input("Enter Dish Name: ")
ingredients = input("Enter Ingredients: ")
instructions = input("Enter Instructions: ")

cookbook.add_dish(Dish(dish_id, name, ingredients, instructions))
cookbook.show_all()