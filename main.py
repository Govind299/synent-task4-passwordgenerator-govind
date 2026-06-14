import random
import string

def generate_password(length=12):
    """Generates a strong random password."""
    if length < 4:
        print("Password length should be at least 4 to include all character types.")
        return None
        
    # Define character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    numbers = string.digits
    special_characters = string.punctuation

    # Ensure at least one character from each set
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(numbers),
        random.choice(special_characters)
    ]

    # Fill the rest of the password length with a mix of all characters
    all_characters = lowercase + uppercase + numbers + special_characters
    for _ in range(length - 4):
        password.append(random.choice(all_characters))

    # Shuffle the password list to ensure randomness
    random.shuffle(password)

    # Join the list into a string
    return "".join(password)

def main():
    print("=== Secure Password Generator ===")
    while True:
        try:
            length = int(input("Enter desired password length (minimum 4): "))
            if length < 4:
                print("Length must be at least 4. Please try again.")
            else:
                break
        except ValueError:
            print("Invalid input. Please enter a number.")

    password = generate_password(length)
    if password:
        print(f"\nYour generated password is: {password}")
        print("Keep it safe!")

if __name__ == "__main__":
    main()
