# Predefined menu with item numbers, names, and prices
menu = {
    1: ("Chips", 30),
    2: ("Sprite", 80),
    3: ("Candy", 10),
    4: ("Water", 30),
    5: ("Juice", 50)
}
print("\nWelcome")
# Display menu items with their numbers and prices
for num, (item, price) in menu.items():
    print(f"{num}. {item} - {price} Birr")
print("Type 'done' to finish.\n")
# Initialize shopping cart and total cost
cart = []
total = 0
# .strip() removes spaces, .lower() ensures case-insensitive 
#comparison with "done"
choice = input("Enter item number: ").strip().lower()
# Only continue if user didn’t type 'done' at the start
if choice != "done": 
    while True:
# Check if input is a number and exists in the menu
        if choice.isdigit() and int(choice) in menu:
            item, price = menu[int(choice)] 
            cart.append((item, price)) 
            total += price 
            print(f"{item} added to cart.")
 
 # Exit loop if user types "done"
        elif choice == "done":
            break
 # Handle invalid input (non-numeric or invalid number)
        else:
            print("Invalid input")
        choice = input("Enter item number: ").strip().lower()
# Print receipt after checkout
print("\nReceipt")
if cart: # If cart has items
    for item, price in cart:
        print(f"{item} - {price} Birr")
    print(f"Total: {total} Birr")
else: # If user didn’t buy anything
    print("No items selected")