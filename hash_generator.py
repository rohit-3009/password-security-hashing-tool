import re
import hashlib

password = input("Enter the password: ")
if len(password) >= 8 and re.search("[A-Z]",password) and re.search("[a-z]",password) and re.search("[0-9]",password) and re.search(r"[^\w\s]",password):
    print("Your password is strong enough.\nSHA-256 hash:")
    hsh = hashlib.sha256(password.encode()).hexdigest()
    print(hsh)

else:
    print("Your password is weak!\nYour password must contain:\n-At least 8 characters\n-An uppercase\n-A lowercase\n-A number\n-A special symbol")

