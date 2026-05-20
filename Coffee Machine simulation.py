# -----------------------------
# COFFEE MACHINE SIMULATION
# -----------------------------

# Initial resources (machine state)
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money": 0
}

# Drink recipes (what each drink requires)
MENU = {
    "espresso": {
        "water": 50,
        "milk": 0,
        "coffee": 18,
        "cost": 2.5
    },
    "latte": {
        "water": 200,
        "milk": 150,
        "coffee": 24,
        "cost": 3.0
    },
    "cappuccino": {
        "water": 250,
        "milk": 100,
        "coffee": 24,
        "cost": 3.5
    }
}

def check_resources(drink):
    """Checks if enough resources exist for the selected drink."""

    ingredients = MENU[drink]

    if resources["water"] < ingredients["water"]:
        print("Not enough water.")
        return False

    if resources["milk"] < ingredients["milk"]:
        print("Not enough milk.")
        return False

    if resources["coffee"] < ingredients["coffee"]:
        print("Not enough coffee.")
        return False

    return True

def process_payment():
    """Handles coin input and returns total money inserted."""

    print("Insert coins.")

    quarters = int(input("How many quarters?: ")) * 0.25
    dimes = int(input("How many dimes?: ")) * 0.10
    nickels = int(input("How many nickels?: ")) * 0.05
    pennies = int(input("How many pennies?: ")) * 0.01

    total = quarters + dimes + nickels + pennies
    return total

def is_payment_successful(payment, cost):
    """Checks if payment is sufficient."""

    if payment >= cost:
        change = round(payment - cost, 2)
        print(f"Here is ${change} in change.")
        return True
    else:
        print("Not enough money. Money refunded.")
        return False

def make_coffee(drink):
    """Deducts ingredients and updates machine state."""

    ingredients = MENU[drink]

    resources["water"] -= ingredients["water"]
    resources["milk"] -= ingredients["milk"]
    resources["coffee"] -= ingredients["coffee"]

    resources["money"] += ingredients["cost"]

    print(f"Here is your {drink} . Enjoy!")

machine_on = True

while machine_on:

    choice = input("What would you like? (espresso/latte/cappuccino): ")

    if choice == "off":
        machine_on = False
        print("Shutting down machine.")

    elif choice == "report":
        print(resources)

    elif choice in MENU:

        if check_resources(choice):

            payment = process_payment()

            if is_payment_successful(payment, MENU[choice]["cost"]):
                make_coffee(choice)

    else:
        print("Invalid selection.")