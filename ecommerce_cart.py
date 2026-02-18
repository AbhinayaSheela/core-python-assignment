#E-Commerce Cart System
#Calculating total cart price and applying 10% discount if more than 5 items.
def calculate_total(cart_items: dict) -> float:
    #Calculating total price of items in cart.
    #Applying 10% discount if more than 5 items.
    if not cart_items:
        return 0
    total = sum(cart_items.values())
    if len(cart_items) > 5:
        total *= 0.9  # Applying 10% discount
    return total
def main():
    cart_items = {
        'Mobile': 50000,
        'Headphones': 2000,
        'Charger': 500,
        'Speaker': 1500
    }
    total_price = calculate_total(cart_items)
    if total_price == 0:
        print("Cart is empty.")
    else:
        print(f"Total Price: {total_price}")
if __name__ == "__main__":
    main()