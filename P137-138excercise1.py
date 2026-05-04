# Exercise 1: Shopping Cart Menu

cart = []

while True:
    print("\n--- Shopping Cart Menu ---")
    print("1. Add Item")
    print("2. Remove Item")
    print("3. View Cart")
    print("4. Display Total Items")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        item = input("Enter item to add: ")
        cart.append(item)
        print(f"'{item}' has been added to the cart.")

    elif choice == '2':
        item = input("Enter item to remove: ")
        if item in cart:
            cart.remove(item)
            print(f"'{item}' has been removed from the cart.")
        else:
            print(f"'{item}' is not in your cart.")

    elif choice == '3':
        print("\nItems in your cart:")
        if len(cart) == 0:
            print("Your cart is empty.")
        else:
            for item in cart:
                print(f"- {item}")

    elif choice == '4':
        print(f"\nTotal items in cart: {len(cart)}")

    elif choice == '5':
        print("Exiting program. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 5.")