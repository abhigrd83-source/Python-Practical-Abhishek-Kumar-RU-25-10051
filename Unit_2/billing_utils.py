# Name: Abhishek Kumar
# ERP/Roll Number: RU-25-10051
# Unit: 2
# Helper module for Question 2.1

def calculate_bill(cart, inventory):
    subtotal = sum(inventory[code]["price"] * quantity for code, quantity in cart)

    # Tiered discount based on subtotal.
    if subtotal >= 1000:
        discount = subtotal * 0.15
    elif subtotal >= 500:
        discount = subtotal * 0.10
    elif subtotal >= 200:
        discount = subtotal * 0.05
    else:
        discount = 0

    taxable_amount = subtotal - discount
    gst = taxable_amount * 0.05
    final_amount = taxable_amount + gst
    return subtotal, discount, gst, final_amount
