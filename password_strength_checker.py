import string

# User se password input lena
password = input("Enter your password: ")

# Password strength check karne ke liye score
score = 0

# 1. Length check
if len(password) >= 8:
    score += 1

# 2. Uppercase letter check
if any(char.isupper() for char in password):
    score += 1

# 3. Number check
if any(char.isdigit() for char in password):
    score += 1

# 4. Symbol check
if any(char in string.punctuation for char in password):
    score += 1

# Result display
print("\nPassword Analysis")
print("------------------")

if score <= 1:
    print("Password Strength: Weak")
elif score <= 3:
    print("Password Strength: Medium")
else:
    print("Password Strength: Strong")