from shopping_utils import add_item, remove_item, unique_items, bill_summary

cart = []
while True:
    choice = input("Choose an action: add, remove, or done: ").strip().lower()
    if choice == "done":
        break
    elif choice == "add":
        item = input("Enter the item name: ").strip()
        if not item:
            print("Item name cannot be empty.")
            continue
        try:
            price = float(input(f"Enter the price for {item}: "))
            add_item(cart, item, price)
        except ValueError as e:
            print(f"Error: {e}")
    elif choice == "remove":
        item = input("Enter the item name to remove: ").strip()
        if any(cart_item["item"] == item for cart_item in cart):
            remove_item(cart, item)
        else:
            print(f"{item} is not in the cart.")
    else:
        print("Invalid action. Please enter add, remove, or done.")

print("Unique items in the cart:", unique_items(cart))
print("Bill summary (total items, total cost):", bill_summary(cart))
