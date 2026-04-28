amount = int(input("Enter amount: "))
premium = input("Premium user (Yes/No): ")

discount = 0

# Base discount
if amount >= 5000:
  
    discount = 0.20 * amount
elif amount >= 3000:
    discount = 0.10 * amount

# Extra premium discount
if premium == "Yes":
    discount += 0.05 * amount

final_amount = amount - discount

print("Final Amount = ₹", final_amount)
  

