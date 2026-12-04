"""
Main script to run the Car Rental System's command-line interface.

This script is responsible only for user interaction. It delegates all core
business logic to the classes defined in the 'rental_classess' module.
This sepration of concerns is a key principle of good software design
"""

# Import the neccessary classess from our other file.
from rental_classes import RentalShop, Customer
# Import the sleep function adds pauses for a better user experince.
from time import sleep

# --- Constants ---
# Define initial stok in a single, clear dictionary. Easy to modify.
INITIAL_STOCK = {"hatchback": 4, "sedan": 3, "suv": 3}
# Define a delay constant to avoid instanly re-prompting the user.
DELAY = 2

def main():
  """Main function to run the application loop."""
  #  Create the single, central RentalShop object that will manage everything.
  shop = RentalShop(INITIAL_STOCK)
  # Create a dictionary to store and manage all customer objects.
  customers = {}

  print("--- Welcome to the Premier Car Rental System ---")

  # The main application loop. It runs forever until the user chooses to exit.
  while True:
    # Display the main options to th user.
    print("\nWhat would you like to do?")
    print("  1. Rent a car")
    print("  2. Return a car")
    print("  3. View available cars")
    print("  4. Exit")
    choice = input("Enter your choice (1-4): ")

    # Route the user's choice to the appropraite function.
    # This keeps the main loop clean and readable.
    if choice == '1':
      rent_car_dialog(shop, customers)
    elif choice == '2':
      return_car_dialog(shop, customers)
    elif choice == '3':
      display_stock_dialog(shop)
    elif choice == '4':
      print("\nThank you for using our service. Goodbye!")
      break  # This is the only way to exit the 'while' loop.
    else:
        # Handle invalid input
      print("\nInvalid choice. PLease enter a number from 1 to 4.")

    # Pause briefly before showing the menu again.
    sleep(DELAY)

def display_stock_dialog(shop: RentalShop):

    """Handles the user dialog for displaying available stock."""
    
    print("\n--- Available Car Stock ---")
    stock = shop.get_available_stock()
    for model, count in stock.items():
        print(f"- {model.capitalize()}: {count} available")
    print("---------------------------")

def rent_car_dialog(shop: RentalShop, customers: dict):
    """Handles the user dialog for renting a car."""
    print("\n--- Rent a Car ---")
    # Get and validate the customer's name.
    name = input("Please Enter your name: ").strip()
    if not name:
      print("Error: Name cannot be empty")
      return

    # Check if this is a new customer. If also, create a new Customer object.
    if name not in customers:
      vip_response = input("Do you have a VIP card? (yes/no): ").lower()
      # Create the customer object ith the correct VIP Status.
      customers[name] = Customer(name, is_vip=(vip_response == 'yes'))
    # Retrieve the customer object from our records.
    customer = customers[name]


    model = input("Enter the car model you wish to rent (hatchback, sedan, suv): ")

    # Use a try-except block to handle cases where the user enters non-numeric text.
    try:
        days_str = input(f"Enter number of days to rent the {model.capitalize()}: ")
        days = int(days_str)
        # Add a logical check for a valid number of days.
        if days <= 0:
          print("\nError: Rental duration must be a positive number.")
          return
    except ValueError:
      print("\nError: Invalid input. Please enter a whole number for days.")
      return

    # Delegate the entire rental process to the shop object.
    success, message = shop.process_rental(customer, model, days)
    # Print the result message, whether it was a success or an error.
    print(f"\n{message}")

def return_car_dialog(shop: RentalShop, customers: dict):
    """Handles the user dialog for returning a car."""
    print("\n--- Return a Car ---")
    name = input("Please enter your name: ").strip()
    # Check if the customer exists in our system.
    if name not in customers:
        print("Error: No record found for that customer name.")
        return
    customer = customers[name]

    model = input("Enter the car model you are returning: ")

    # Delegate the entire return process to the shop object.
    success, message = shop.process_return(customer, model)
    # Print the final bill or any error message.
    print(f"\n{message}")

"""
 This is a standard Python construct. It ensures that the 'main()' function
 is called only when this script is executed directly (not when it's imported).
  """
if __name__ == "__main__":
  main()
