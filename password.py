import random
import string

print("Password Generator")

# Step 1: Ask the user for password length
length = int(input("Enter the desired password length: "))

# Step 2: Ask for complexity
print("\nChoose password complexity:")
print("1. Easy   (only letters)")
print("2. Medium (letters + digits)")
print("3. Strong (letters + digits + symbols)")
choice = int(input("Enter your choice (1/2/3): "))

# Step 3: Set character pool based on choice
if choice == 1:
    characters = string.ascii_letters
elif choice == 2:
    characters = string.ascii_letters + string.digits
else:
    characters = string.ascii_letters + string.digits + string.punctuation

# Step 4: Generate password
password = ''.join(random.choice(characters) for i in range(length))

# Step 5: Display result
print("\nYour generated password is:", password)
