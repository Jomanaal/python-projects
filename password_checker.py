password = input("Enter your password")

has_upper = any(char.isupper() for char in password)
has_lower = any(char.islower() for char in password)
has_digit = any(char.isdigit() for char in password)
has_special = not password.isalnum()

if len(password) < 8:
    print("Weak password: too short")
elif not has_upper:
    print("Weak password: add an uppercase letter")
elif not has_lower:
    print("Weak password: add a lowercase letter")
elif not has_digit:
    print("Weak password: add a number")
elif not has_special:
    print("Weak password: add a special character")
else:
    print("Strong password!")