# tip_calculator.py - Interactice Tip Calculator

print("=" * 35)
print("Tip Calculator")
print("=" * 35)

# Get the bill amount from the user
bill_text = input("Enter the bill amount: $")  
bill_amount = float(bill_text)

# Get the tip percentage from the user
tip_15 = bill_amount * 0.15
tip_18 = bill_amount * 0.18
tip_20 = bill_amount * 0.20
tip_25 = bill_amount * 0.25

total_15 = bill_amount + tip_15
total_18 = bill_amount + tip_18 
total_20 = bill_amount + tip_20
total_25 = bill_amount + tip_25

# Ask how many people are splitting the bill
num_people = int(input("How many people are splitting the bill? ")) 

# Calculate the amount each person should pay
amount_per_person_15 = total_15 / num_people
amount_per_person_18 = total_18 / num_people
amount_per_person_20 = total_20 / num_people
amount_per_person_25 = total_25 / num_people

# Display the results
print(f"\nWith a ${bill_amount:.2f} bill:")
print(f"Number of people: {num_people}")
print("=" * 35)
print(f"{'Tip %':<10} {'Tip Amount':<10} {'Total':<10} {'Per Person':<10}")
print("=" * 35)
print(f"{'15%':<10} ${tip_15:<10.2f} ${total_15:<10.2f} ${amount_per_person_15:<10.2f}")
print(f"{'18%':<10} ${tip_18:<10.2f} ${total_18:<10.2f} ${amount_per_person_18:<10.2f}")
print(f"{'20%':<10} ${tip_20:<10.2f} ${total_20:<10.2f} ${amount_per_person_20:<10.2f}")
print(f"{'25%':<10} ${tip_25:<10.2f} ${total_25:<10.2f} ${amount_per_person_25:<10.2f}")
print("=" * 35)