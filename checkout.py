def checkout(price, quantity):
    """Calculate the total cost of purchased items."""
    total = price * quantity
    return total

print("Checkout total:", checkout(10, 2))