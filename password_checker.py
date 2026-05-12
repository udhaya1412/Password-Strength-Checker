import string

password = input("Enter your password: ")

score = 0

# Length check
if len(password) >= 8:
    score += 1
else:
    print("Password should be at least 8 characters")

# Uppercase check
if any(char.isupper() for char in password):
    score += 1
else:
    print("Add one uppercase letter")

# Lowercase check
if any(char.islower() for char in password):
    score += 1
else:
    print("Add one lowercase letter")

# Number check
if any(char.isdigit() for char in password):
    score += 1
else:
    print("Add one number")

# Special character check
if any(char in string.punctuation for char in password):
    score += 1
else:
    print("Add one special character")

# Result
print("\nPassword Strength:")

if score <= 2:
    print("Weak Password")
elif score <= 4:
    print("Medium Password")
else:
    print("Strong Password")