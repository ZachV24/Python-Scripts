from prettytable import PrettyTable
MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}
table = PrettyTable()
table.field_names = ["Drink", "Water (ml)", "Milk (ml)", "Coffee (g)", "Cost"]

for drink, details in MENU.items():
    ingredients = details["ingredients"]
    water = ingredients.get("water", 0)
    milk = ingredients.get("milk", 0)
    coffee = ingredients.get("coffee", 0)
    cost = f"${details['cost']:.2f}"
    table.align = "l"
    table.add_row([drink, water, milk, coffee, cost])

print(table)
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

def check_resources(order_ingredients):
    """Returns True when order can be made, False if ingredients are insufficient."""
    for item in order_ingredients:
        if order_ingredients[item] > resources[item]:
            print(f"Sorry, there is not enough {item}.")
            return False
    return True

def process_coins():
    """Returns the total calculated from coins inserted."""
    print("Please insert coins.")
    total = int(input("How many quarters?: ")) * 0.25
    total += int(input("How many dimes?: ")) * 0.10
    total += int(input("How many nickels?: ")) * 0.05
    total += int(input("How many pennies?: ")) * 0.01
    return total

def make_drink(drink_name, order_ingredients):
    for item in order_ingredients:
        resources[item] -= order_ingredients[item]
    print(f"Here is your {drink_name}. Enjoy!")


is_on = True
cost = 0
while is_on:
    choice = str(input("What would you like? (espresso/latte/cappuccino): "))
    if choice == "off":
        is_on = False
        print("You have turned the coffee machine off.")
    elif choice == "report":
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Total Spent: ${cost}")
    elif choice in MENU:
        drink = MENU[choice]
        if check_resources(drink["ingredients"]):
            payment = process_coins()
            if payment >= drink["cost"]:
                change = round(payment - drink["cost"], 2)
                if change > 0:
                    print(f"Here is ${change} in change.")
                cost += drink["cost"]
                make_drink(choice, drink["ingredients"])
            else:
                print(f"sorry, that's not enough money. Money refunded.")
    else:
        print(f"Sorry, that's not a valid option. Please try again.")
