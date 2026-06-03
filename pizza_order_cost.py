# Prompt user for order details
pizza_size = input("Enter pizza size (small or large): ").lower()
number_of_toppings = int(input("Enter number of toppings: "))
delivery_distance = float(input("Enter delivery distance in miles: "))

# Determine base pizza cost
if pizza_size == "small":
    base_cost = 8
elif pizza_size == "large":
    base_cost = 12
else:
    print("Invalid pizza size entered.")
    exit()

# Calculate topping cost
topping_cost = number_of_toppings * 1

# Calculate delivery fee
if delivery_distance <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (delivery_distance - 5) * 1

# Calculate total cost
total_cost = base_cost + topping_cost + delivery_fee

# Display order summary
print("\n----- Pizza Order Summary -----")
print(f"Pizza Size: {pizza_size.capitalize()}")
print(f"Base Cost: ${base_cost:.2f}")
print(f"Topping Cost: ${topping_cost:.2f}")
print(f"Delivery Fee: ${delivery_fee:.2f}")
print(f"Total Cost: ${total_cost:.2f}")