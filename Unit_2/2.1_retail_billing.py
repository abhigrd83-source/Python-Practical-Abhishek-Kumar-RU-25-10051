# Name: Abhishek Kumar
# ERP/Roll Number: RU-25-10051
# Unit: 2
# Question: 2.1 - Modular Retail Inventory & Billing System

import math
from datetime import datetime
from billing_utils import calculate_bill

inventory = {
    "P101": {"name": "Notebook", "price": 50, "stock": 20, "category": "Stationery"},
    "P102": {"name": "Pen", "price": 10, "stock": 50, "category": "Stationery"},
    "P103": {"name": "Bottle", "price": 120, "stock": 15, "category": "Accessories"},
    "P104": {"name": "USB Cable", "price": 180, "stock": 10, "category": "Electronics"}
}
promotional_categories = {"Stationery", "Accessories"}

cart = []

while True:
    print("\n1. Show inventory")
    print("2. Add item to cart")
    print("3. Generate invoice")
    print("0. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        for code, item in inventory.items():
            print(code, item)

    elif choice == "2":
        code = input("Enter product code: ").upper()
        if code not in inventory:
            print("Product not found.")
            continue
        try:
            quantity = int(input("Enter quantity: "))
        except ValueError:
            print("Quantity must be a number.")
            continue
        if quantity <= 0 or quantity > inventory[code]["stock"]:
            print("Invalid quantity or insufficient stock.")
            continue
        cart.append((code, quantity))
        inventory[code]["stock"] -= quantity
        print("Item added to cart.")

    elif choice == "3":
        if not cart:
            print("Cart is empty.")
            continue

        categories = {inventory[code]["category"] for code, quantity in cart}
        matched_promotions = categories.intersection(promotional_categories)
        total, discount, gst, final_amount = calculate_bill(cart, inventory)

        print("\n========== RETAIL INVOICE ==========")
        for code, quantity in cart:
            item = inventory[code]
            print(item["name"], "x", quantity, "=", item["price"] * quantity)
        print("Unique purchased categories:", categories)
        print("Promotional category match:", matched_promotions)
        print("Subtotal: Rs.", round(total, 2))
        print("Discount: Rs.", round(discount, 2))
        print("GST: Rs.", round(gst, 2))
        print("Final amount: Rs.", round(final_amount, 2))
        print("Invoice date/time:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
        cart.clear()

    elif choice == "0":
        print("Thank you.")
        break
    else:
        print("Invalid choice.")
