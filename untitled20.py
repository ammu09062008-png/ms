# Simple user authentication system

# Predefined credentials
correct_username = "admin"
correct_password = "password123"

# Maximum number of attempts
max_attempts = 3
attempt = 1

while attempt <= max_attempts:
    print(f"\nAttempt {attempt} of {max_attempts}")

    # Ask for user input
    username = input("Enter username: ")
    password = input("Enter password: ")

    # Verify credentials
    if username == correct_username and password == correct_password:
        print("Login successful!")
        break
    else:
        print("Incorrect username or password.")
        attempt += 1

# If user failed all attempts
if attempt > max_attempts:
    print("All attempts exhausted. Login failed.")