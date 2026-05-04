# Exercise 3: Temperature Readings

temperatures = []

print("--- Daily Temperature Tracker ---")
print("Enter daily temperatures one by one. Type 'done' when you are finished.")

# a. Accept daily temperature input and b. Keep in a list
while True:
    user_input = input("Enter temperature: ")

    if user_input.lower() == 'done':
        break

    try:
        temp = float(user_input)
        temperatures.append(temp)
    except ValueError:
        print("Invalid input. Please enter a valid number.")

# c. Execute calculations if the list is not empty
if len(temperatures) > 0:
    # c.1 Calculate average
    avg_temp = sum(temperatures) / len(temperatures)

    # c.2 Highest and lowest
    highest_temp = max(temperatures)
    lowest_temp = min(temperatures)

    # c.3 Sorted list (ascending)
    sorted_temps = sorted(temperatures)

    print("\n--- Temperature Summary ---")
    print(f"Average temperature: {avg_temp:.2f}")
    print(f"Highest temperature: {highest_temp}")
    print(f"Lowest temperature: {lowest_temp}")
    print(f"Sorted temperatures: {sorted_temps}")
else:
    print("\nNo temperature data was entered.")