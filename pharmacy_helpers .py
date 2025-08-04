# pharmacy_helpers.py

def greet_customer(name):
    print(f"Welcome to the pharmacy, {name}!")

def calculate_discount(price, discount_percentage):
    discount = price * (discount_percentage / 100)
    return price - discount

def stock_warning(quantity):
    if quantity < 5:
        print("warning: low stock!")
    else:
        print("Stock is sufficient.")