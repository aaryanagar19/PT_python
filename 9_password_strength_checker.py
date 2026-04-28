password = input("Enter password: ")

has_digit = False
has_upper = False
has_special = False

for ch in password:
    if ch.isdigit():
        has_digit = True
    elif ch.isupper():
        has_upper = True
    elif not ch.isalnum():
        has_special = True

missing = ""

if len(password) < 8:
    missing += "length < 8, "

if not has_digit:
    missing += "digit, "

if not has_upper:
    missing += "uppercase, "

if not has_special:
    missing += "special character, "

if missing == "":
    print("Strong Password")
else:
    print("Weak Password: Missing", missing[:-2])