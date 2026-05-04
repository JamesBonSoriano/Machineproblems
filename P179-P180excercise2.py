# Exercise 2: Inventory Management

inventory = {}

# a. Add a new product
inventory['Servers'] = 50
print("Servers added with quantity 50.")

inventory['Routers'] = 30
print("Routers added with quantity 30.")

inventory['Switches'] = 20
print("Switches added with quantity 20.")

# b. Update the stock quantity
inventory['Routers'] = 45
print("Routers quantity updated to 45.")

# c. Remove a product
if 'Switches' in inventory:
    del inventory['Switches']
    print("Switches removed from the inventory.")

# d. Display all products and quantities
print("\n-----")
print("Current Inventory:")
for product, quantity in inventory.items():
    print(f"{product}: {quantity}")