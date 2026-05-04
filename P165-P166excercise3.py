# Exercise 3: Warehouse and Store Items

warehouse_items = {'monitor', 'switch', 'router', 'server', 'mouse', 'keyboard'}
store_items = {'webcam', 'monitor', 'router', 'headset', 'mouse'}

print(f"Warehouse items: {warehouse_items}")
print(f"Store items: {store_items}")

# a. Items present in the warehouse but not in the store (Difference)
warehouse_only = warehouse_items.difference(store_items)
print(f"Items only in warehouse: {warehouse_only}")

# b. Items available in both (Intersection)
in_both = warehouse_items.intersection(store_items)
print(f"Items available in both: {in_both}")

# c. Items only in the store (Difference)
store_only = store_items.difference(warehouse_items)
print(f"Items only in store: {store_only}")