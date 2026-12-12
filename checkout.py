def checkout(price, quantity):
    """Calculate the total cost of purchased items."""
    total = price * quantity
    return total +5

print(checkout(10, 2))