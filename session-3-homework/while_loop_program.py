valid = False

while not valid:
    pwd = input("Enter a password (8+ chars, with Upper, Lower, and Digit): ")
    
    # Initialize flags and counter
    has_upper = False
    has_lower = False
    has_digit = False
    i = 0  # Index counter for the string
    
    # First check: Length
    if len(pwd) < 8:
        print("Too short! Try again.")
        continue  # Restarts the while loop immediately

    # Second check: Loop through the string using 'while' instead of 'for'
    while i < len(pwd):
        char = pwd[i]
        
        if char.isupper():
            has_upper = True
        if char.islower():
            has_lower = True
        if char.isdigit():
            has_digit = True
            
        i += 1  # Increment the index to move to the next character

    # Final check: Did we find everything?
    if has_upper and has_lower and has_digit:
        print("Strong password accepted!")
        valid = True
    
    if not valid:
        print("Still weak! Make sure you have Uppercase, Lowercase, and a Number.")

print("Done.")