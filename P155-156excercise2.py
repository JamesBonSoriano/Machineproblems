# 2. Product Inventory System using Tuples

# a. Create a list of at least 5 product tuples
# Format: (Product_Name, Category, Quantity, Price)
products = [
    ("Laptop", "Electronics", 10, 1200.00),
    ("Router", "Networking", 50, 80.50),
    ("Monitor", "Electronics", 15, 250.00),
    ("Keyboard", "Accessories", 30, 75.00),
    ("Mouse", "Accessories", 40, 25.00)
]

# b. Display All Products (formatted as a tuple of tuples based on the image)
print(f"All products in inventory: {tuple(products)}\n")

# c. Display the first and last product in the list.
print(f"First product: {products[0]}")
print(f"Last product: {products[-1]}\n")

# d. Display the category of the third product using indexing.
# The third product is at index 2, and the category is at index 1 within that tuple.
print(f"Category of the third product ('{products[2][0]}'): {products[2][1]}\n")

# e. Concatenate two tuples to simulate new stock arrivals.
current_stock_tuple = tuple(products)
new_arrival = (("Webcam", "Accessories", 20, 45.00),)  # A tuple containing one product tuple
updated_inventory = current_stock_tuple + new_arrival
print(f"Simulating new arrival via concatenation... New inventory size: {len(updated_inventory)} items.\n")

# f. Display the total number of products using len()
print(f"Total number of products in original list: {len(products)}\n")


# g. Define a function that calculates total inventory value and average product price, and returns both as a tuple.
def calculate_inventory_stats(inventory_list):
    total_value = 0
    total_price_sum = 0

    for item in inventory_list:
        quantity = item[2]
        price = item[3]

        total_value += (quantity * price)
        total_price_sum += price

    average_price = total_price_sum / len(inventory_list)

    # Return as a tuple
    return (total_value, average_price)


# Execute the function and unpack/display the results
stats_tuple = calculate_inventory_stats(products)
print(f"Inventory Statistics Tuple (Total Value, Avg Price): {stats_tuple}")
print(f"-> Total Value: ${stats_tuple[0]:,.2f}")
print(f"-> Average Price: ${stats_tuple[1]:,.2f}")
