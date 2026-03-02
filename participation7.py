print("Welcome, enter pizza toppings (write 'quit' to stop).")

# flag for loop
want_toppings: bool = True

while want_toppings:
    topping: str = input("Enter a topping: ")

    # guard clause to ensure string input
    if not topping.isalpha():
        print("The input is invalid, please re-enter a string input.")
        continue

    # to check if user wants to quit
    if topping.lower() == "quit":
        want_toppings = False

    else:
        print(f"{topping} has been added to your pizza.")
        print("")