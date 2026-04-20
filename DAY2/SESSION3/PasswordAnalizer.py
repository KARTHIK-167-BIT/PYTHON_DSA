def has_uppercase(password):
    return any(char.isupper() for char in password)

def has_lowercase(password):
    return any(char.islower() for char in password)

def has_digit(password):
    return any(char.isdigit() for char in password)

def has_special_char(password):
    return any(not char.isalnum() for char in password)

n = input("Enter password: ")
if len(n) >= 8:
    if has_uppercase(n) and has_lowercase(n) and has_digit(n) and has_special_char(n):
        print("Password is strong")
    else:
        print("Password is not strong")
else:
    print("At least have 8 characters")