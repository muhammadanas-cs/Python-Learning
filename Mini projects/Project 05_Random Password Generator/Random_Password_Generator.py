
import string
import secrets

# Function to generate password
def generate_password(length, characters):
    password = ""

    for i in range(length):
        password += secrets.choice(characters)

    return password


# Function to check password strength
def check_strength(password):

    length = len(password)

    # Check which character types are present
    has_lower = any(c in string.ascii_lowercase for c in password)
    has_upper = any(c in string.ascii_uppercase for c in password)
    has_digits = any(c in string.digits for c in password)
    has_special = any(c in string.punctuation for c in password)

    # Count the different character types
    types = sum([has_lower, has_upper, has_digits, has_special])

    # Determine password strength
    if length >= 12 and types >= 3:
        return "Strong"
    elif length >= 8 and types >= 2:
        return "Medium"
    else:
        return "Weak"


# Main Program
print("---- Random Password Generator ----")

print("\nChoose Password Type:")
print("1. Letters Only")
print("2. Numbers Only")
print("3. Letters + Special Characters")
print("4. Mix (Letters + Numbers + Special Characters)")

try:
    choice = int(input("\nEnter your choice (1-4): "))

    # Select characters according to user choice
    if choice == 1:
        characters = string.ascii_letters

    elif choice == 2:
        characters = string.digits

    elif choice == 3:
        characters = string.ascii_letters + string.punctuation

    elif choice == 4:
        characters = string.ascii_letters + string.digits + string.punctuation

    else:
        print("Invalid choice! Please select between 1 and 4.")
        characters = ""

    # Generate password if choice is valid
    if characters:
        length = int(input("Enter password length: "))

        if length < 4:
            print("Password length should be at least 4!")

        else:
            pwd = generate_password(length, characters)
            strength = check_strength(pwd)

            print("\n---- Generated Password ----")
            print("Password:", pwd)
            print("Strength:", strength)

except ValueError:
    print("Please enter a valid number!")
