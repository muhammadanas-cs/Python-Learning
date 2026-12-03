
import string #Python's built-in string module provides ready-made character collections.
import secrets #Provides secure random selection.

# Function to generate a random password
def generate_password(length, characters):

    password = ""  # Empty string to store the generated password

    # Repeat the loop according to the required password length
    for i in range(length):

        # secrets.choice() securely selects one random character
        # from the given characters string and adds it to the password
        password += secrets.choice(characters)

    return password  # Return the completed password


# Function to check password strength
def check_strength(password):

    # len() counts the total number of characters in the password
    length = len(password)

    # Check whether the password contains lowercase letters (a-z)
    # any() returns True if at least one character matches the condition
    has_lower = any(c in string.ascii_lowercase for c in password)

    # Check whether the password contains uppercase letters (A-Z)
    has_upper = any(c in string.ascii_uppercase for c in password)

    # Check whether the password contains numbers (0-9)
    has_digits = any(c in string.digits for c in password)

    # Check whether the password contains special characters (!, @, #, etc.)
    has_special = any(c in string.punctuation for c in password)

    # Count how many different character types are present
    # True is counted as 1 and False is counted as 0
    types = sum([has_lower, has_upper, has_digits, has_special])

    # Check password strength based on length and character variety
    if length >= 12 and types >= 3:
        return "Strong"

    elif length >= 8 and types >= 2:
        return "Medium"

    else:
        return "Weak"


# Main Program
print("---- Random Password Generator ----")

# Display password type options
print("\nChoose Password Type:")
print("1. Letters Only")
print("2. Numbers Only")
print("3. Letters + Special Characters")
print("4. Mix (Letters + Numbers + Special Characters)")

try:
    # Take user's choice and convert input into an integer
    choice = int(input("\nEnter your choice (1-4): "))

    # Select the available characters according to user's choice

    if choice == 1:
        # ascii_letters contains both lowercase and uppercase letters
        characters = string.ascii_letters

    elif choice == 2:
        # digits contains numbers from 0 to 9
        characters = string.digits

    elif choice == 3:
        # Combine letters and special characters using +
        characters = string.ascii_letters + string.punctuation

    elif choice == 4:
        # Combine letters, numbers and special characters
        characters = string.ascii_letters + string.digits + string.punctuation

    else:
        # If the user enters anything outside 1-4, show an error
        print("Invalid choice! Please select between 1 and 4.")

        # Empty string ensures password generation is skipped
        characters = ""

    # Generate password only if the selected choice is valid
    if characters:

        # Ask the user for the required password length
        length = int(input("Enter password length: "))

        # Check whether the password length is at least 4
        if length < 4:
            print("Password length should be at least 4!")

        else:
            # Call generate_password() and store the returned password
            pwd = generate_password(length, characters)

            # Call check_strength() to evaluate the generated password
            strength = check_strength(pwd)

            # Display the generated password and its strength
            print("\n---- Generated Password ----")
            print("Password:", pwd)
            print("Strength:", strength)

# Handle invalid integer inputs instead of crashing the program
except ValueError:
    print("Please enter a valid number!")
