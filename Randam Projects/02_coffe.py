# Class representing a coffee item with name and price
class Coffee:
    def __init__(self, name, price):
        # Initializes a coffee item
        self.name = name
        self.price = price

# Class to manage a customer's order
class Order:
    def __init__(self):
        # Initializes an empty list to store ordered coffee items
        self.items = []

    def add_item(self, coffee):
        # Adds a selected coffee item to the order
        self.items.append(coffee)
        print(f"Added {coffee.name} to your order.")

    def total(self):
        # Calculates the total price of all coffee items in the order
        return sum(item.price for item in self.items)
    
    def show_order(self):
        # Displays the list of ordered items along with their prices and total cost
        if not self.items:
            print("No items in order.")
            return
        print("\nYour Order:")
        for i, item in enumerate(self.items, 1):
            print(f"{i}. {item.name} - ${item.price}")
        print(f"Total: ${self.total()}\n")

    def checkout(self):
        # Asks the user to confirm checkout and then clears the order if confirmed
        if not self.items:
            print("Your cart is empty.")
            return
        self.show_order()
        confirm = input("Proceed to checkout? (yes/no): ").strip().lower()
        if confirm == 'yes':
            print("Order confirmed! Thank you.")
            self.items.clear()
        else:
            print("Checkout cancelled.")

# Main function to display the menu and handle user choices
def main():
    menu = [
        Coffee("Espresso", 2.5),
        Coffee("Latte", 3.5),
        Coffee("Cappuccino", 3.0),
        Coffee("Americano", 2.0)
    ]

    order = Order()

    while True:
        # Display the coffee menu and options
        print("\n---- Coffee Menu ----")
        for i, coffee in enumerate(menu, 1):
            print(f"{i}. {coffee.name} - ${coffee.price}")
        print("5. View Order")
        print("6. Checkout")
        print("7. Exit")

        choice = input("Choose an option: ").strip()

        # Handle user input for menu selection
        if choice in ['1', '2', '3', '4']:
            order.add_item(menu[int(choice) - 1])
        elif choice == '5':
            order.show_order()
        elif choice == '6':
            order.checkout()
        elif choice == '7':
            print("Thank you for visiting. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

# Entry point of the program
if __name__ == "__main__":
    main()
