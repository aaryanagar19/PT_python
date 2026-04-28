units = int(input("Enter number of units: "))

bill = 0

# Slab calculation
if units <= 100:
    bill = units * 1.5
elif units <= 200:
    bill = (100 * 1.5) + (units - 100) * 3.5
else:
    bill = (100 * 1.5) + (100 * 3.5) + (units - 200) * 5

# Add fixed charge
bill = bill + 50

# Add surcharge if applicable
if bill > 2000:
    bill = bill + (0.10 * bill)

print("Total Bill = ₹", bill)