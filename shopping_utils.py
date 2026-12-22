def add_item(cart,item,price):
    if price < 0:
        raise ValueError("Price cannot be negative.")
    cart.append({"item": item, "price": price})

def remove_item(cart,item):
    for i in cart:
        if i["item"] == item:
            cart.remove(i)
            return
        
def unique_items(cart):
    unique = set()
    for i in cart:
        unique.add(i["item"])
    return unique

def bill_summary(cart):
    total_items = len(cart)
    total_cost = sum(i["price"] for i in cart)
    return total_items, total_cost