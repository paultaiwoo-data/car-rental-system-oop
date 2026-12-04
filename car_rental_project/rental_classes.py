### It contains the fundamental class definitions for the car rental system

class RentalShop:
  ### manages automobile inventory, pricing, and rental operations. 
  # The constructor (__init__) is called when a new RentalShop object is cretaed
  def __init__(self, initial_stock: dict):
    ### Sets up the RentalShop with a default inventory.  
    ### self.stock holds the count of available cars for each model.
    self.stock = initial_stock
    ### self.rented_cars tracks which customer has rented which car models.
    self.rented_cars = {}

  def get_available_stock(self) -> dict:
   ### Returns the currently available stock for display purposes.
   ###This technique provides a simple way for themain script to retriev stock data.
    return self.stock

  def _get_price(self, model: str, days: int, is_vip: bool) -> int:
    
    #### A stacked dictionary clearly describes each pricing tier. This is easily updatabe
    pricing = {
        "hatchback": {"vip": 20, "long": 25, "short": 30},
        "sedan":     {"vip": 35, "long": 40, "short": 50},
        "suv":       {"vip": 80, "long": 90, "short": 100},
    }
    # The logic prioritises VIP status, then long-term discounts, then the standard rate.
    if is_vip:
      return pricing[model]["vip"]
    if days >= 7:
      return pricing[model]["long"]
    return pricing[model]["short"]

  def process_rental(self, customer: 'Customer', model: str, days: int) -> tuple[bool, str]:
    model = model.lower()
    ### Processes a rental request, including all validation and state changes. 
    ### Use standard input to avoid cassse-sentsitivity conecrns
    ### ____ Vilidation Checks ____
    ### check if the specified car model is available in our system
    if model not in self.stock:
      return False, f"Error: We do not stock '{model}' model."
    ### Determine whether there are any cars of that model left in stock.
    if self.stock.get(model, 0) <= 0:
      return False, f"Sorry, the {model.capitalize()} is currently out of stock."
##### Determine if the customer has already rented  car of this model
    if self.rented_cars.get(customer.name, {}).get(model, 0) > 0:
      return False, f"Error: You have already rented a {model.capitalize()}."

    ### ___ Update State___
    ### Reduce the stock count for renntal models
    self.stock[model] -= 1
    ###### ADD a record for the client if they are new to the rented_cars dictionary.


    if customer.name not in self.rented_cars:
      self.rented_cars[customer.name] = {}
    # Increment the count of this model rented by this customer.
    self.rented_cars[customer.name][model] = self.rented_cars[customer.name].get(model, 0) + 1

    # Update the customer's personal rental record.
    customer.add_rental(model, days)
    # calculate the daily rate for the confirmation message.
    rate = self._get_price(model, days, customer.is_vip)

    # --- Create the Confimation message --
    message = (
        f"Success! {customer.name}, you have rented a {model.capitalize()} for {days} days.\n"
        f"You will be charged £{rate} per day."
    )
    # Return a success flag and the message.
    return True, message

  def process_return(self, customer: 'Customer', model: str) -> tuple[bool, str]:
    """Processes a car return and generates a detailed bill."""
    model = model.lower()

    # Validate that our records show the customer has rented this car model.
    if self.rented_cars.get(customer.name, {}).get(model, 0) <= 0:
      return False, f"Error: Records show you have not rented a {model.capitalize()}."

    # --- Generate Bill Details ---
    # Retrieve the rental duration from the customer's own records.
    days = customer.get_rental_days(model)
    rate = self._get_price(model, days, customer.is_vip)
    total_cost = rate * days

    # --- Update State ---
    # Increment the stock count as the acr is now available again.
    self.stock[model] += 1
    # Decrement the customer's rented count for this model.
    self.rented_cars[customer.name][model] -= 1
    #### Remove the rental information from the customer personal records
    customer.remove_rental(model)

    #### ____ create final bill ____
    bill = (
        f"--- Rental Bill ---\n"
        f"Customer: {customer.name}\n"
        f"Vehicle Returned: {model.capitalize()}\n"
        f"Rental Period: {days} days\n"
        f"Rate per Day: £{rate}\n"
        f"---------------------\n"
        f"Total Cost: £{total_cost}\n"
        f"----- Thank You! -----"
    )
    return True, bill

#### Create a customer clss to store customer-specific information
class Customer:
  #### Reps a standard customer

 ### Contructore for the customer clas 
  def __init__(self, name: str, is_vip: bool = False):
    ##### Arguuments: name(str): the customer's name. is_vip (bool): This flag indicates VIP status and default to false
    self.name = name
    self.is_vip = is_vip
    # A dictionary to store the cars the customer is currently renting and for how long.
    self.current_rentals = {}

  def add_rental(self, model: str, days: int):
    """Records a new rental for the customer."""
    self.current_rentals[model] = days

  def remove_rental(self, model: str):
    """Removes a rental record after the car is returned."""
    if model in self.current_rentals:
      del self.current_rentals[model]

  def get_rental_days(self, model: str) -> int:
    """Retrievs the rental duration for a specific model."""
    return self.current_rentals.get(model, 0)
