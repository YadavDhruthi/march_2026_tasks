
# Write a Python program to generate a bill for a supermarket purchase.
# The program should store the items and their prices in a list of tuples.
# It should then iterate over this list to print out each item along with its price. 
# Finally, calculate and print the total cost of all the items.

items = [
    ("Milk", 70, "liters", 3),
    ("Bread", 50, "packets", 4),
    ("Eggs", 4, "pieces", 2),
    ("Cheese", 50, "kg's", 1),
    ("Apples", 40, "pieces", 5),
    ("bananas", 50, "pieces", 6)
]
print("Supermarket Bill")
print("-----------------------------")
customer_name = input('Enter customer name: ')
print(f"Customer: {customer_name}")
total_cost = 0
print("Item\tPrice\tQuantity\tTotal")
for item, price, unit, quantity in items:
    print(f"{item}\t₹{price:.2f}\t{quantity}\t₹{price * quantity:.2f}")
    total_cost += price * quantity
print("-----------------------------")
print(f"Total Cost: ₹{total_cost:.2f}")
print("Thank you for shopping with us!")
