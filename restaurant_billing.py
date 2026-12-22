menu = {
    "burger": 300,
    "pizza": 600,
    "pasta": 450,
    "salad": 250
}
print("Welcome to the restaurant!")
print("Menu:")
for item, price in menu.items():
    print(f"{item}: {price:.2f}")

def add_to_order():
    order = {}
    while True:
        item = input("enter the item you want to order (or 'done' to finish): ").strip().lower()
        if item == 'done':
            break
        if item not in menu:
            print("item isnt on menu, please choose from the menu.")
            for menu_item, price in menu.items():
                print(f"{menu_item}: {price:.2f}")
            continue
        while True:
            try:
                quantity = int(input("enter the quantity: "))
                if quantity <= 0:
                    raise ValueError
                break
            except ValueError:
                print("Invalid quantity. Please enter a positive whole number.")
        order[item] = order.get(item, 0) + quantity
    return order

def calculate_total(order):
    total = 0
    for item, quantity in order.items():
        subtotal = menu[item] * quantity
        print(f"{item}: {quantity} x {menu[item]:.2f} = {subtotal:.2f}")
        total += subtotal
    return total

def apply_discount(total):
    if total > 500:
        discount = total * 0.1
        total -= discount
        print(f"Discount applied: {discount:.2f}")
    return total

try:
    billing = input("DO YOU WANT TO PLACE ORDER (Y/N): ").strip().lower()
    while billing not in ("y", "n"):
        print("Please enter Y or N.")
        billing = input("DO YOU WANT TO PLACE ORDER (Y/N): ").strip().lower()

    if billing == "y":
        order = add_to_order()
        total = calculate_total(order)
        total = apply_discount(total)
        print(f"Final Total: {total:.2f}")
    else:
        print("Thank you for visiting!")
except (EOFError, KeyboardInterrupt):
    print("\nInput cancelled. Thank you for visiting!")
