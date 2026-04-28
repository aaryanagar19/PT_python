balance = int(input("Balance: "))
withdraw = int(input("Withdraw: "))


if withdraw > (balance - 1000) :
    print("Transaction failed! Insufficient balance violation.")
    