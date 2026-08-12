# Road Trip Budget Planner

print("=== Road Trip Budget Planner ===")

# Get information from the user
destination = input("Enter your destination: ")
distance = float(input("Enter total distance in miles: "))

fuel_efficiency = float(input("Enter your vehicle's MPG: "))
fuel_price = float(input("Enter gas price per gallon: $"))

nights = int(input("Enter number of hotel nights: "))
hotel_price = float(input("Enter hotel cost per night: $"))

food_days = int(input("Enter number of food days: "))
daily_food_budget = float(input("Enter food budget per day: $"))

# Calculate costs
gallons_needed = distance / fuel_efficiency
gas_cost = gallons_needed * fuel_price

hotel_cost = nights * hotel_price
food_cost = food_days * daily_food_budget

total_cost = gas_cost + hotel_cost + food_cost

# Print the results
print("\n=== Road Trip Budget Planner ===")
print()
print(f"Destination: {destination}")
print(f"Distance: {distance:.2f} miles")

print("\n--- Cost Breakdown ---")

print(
    f"Gas ({gallons_needed:.2f} gal @ ${fuel_price:.2f}/gal): "
    f"${gas_cost:.2f}"
)

print(
    f"Hotel ({nights} nights @ ${hotel_price:.2f}): "
    f"${hotel_cost:.2f}"
)

print(
    f"Food ({food_days} days @ ${daily_food_budget:.2f}): "
    f"${food_cost:.2f}")

print("-----------------------------")
print(f"Estimated Total: ${total_cost:.2f}")