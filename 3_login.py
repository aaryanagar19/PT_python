for i in range(3):
    password = input("Enter your password: ")

    if password == "333":
        print("Login successful!")
        break
    else:
        print("Incorrect password. Try again.")
else:
    print("Account locked!")