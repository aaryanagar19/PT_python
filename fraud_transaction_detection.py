amount = 60000
location_match = "No"
transactions = 1

if (amount > 50000 and location_match == "No") or transactions > 3:
    print("Fraud Detected")
else:
    print("Transaction Safe")