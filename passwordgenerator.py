import random
import string

def generate_password():
    print("--- Random Password Generator ---")
    try:
        length = int(input("Enter the desired password length (e.g., 8): "))
        
        if length <= 0:
            print("Please enter a number greater than 0.")
            return
            
        characters = string.ascii_letters + string.digits
        
        password = ''.join(random.choice(characters) for _ in range(length))
        
        print(f"\nYour randomly generated password is: {password}")
        
    except ValueError:
        print("Invalid input. Please enter a whole number.")

if __name__ == "__main__":
    generate_password()