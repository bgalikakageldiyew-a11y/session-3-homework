import time

# We use a huge range to simulate an 'infinite' loop capability
for _ in range(10**6): 
    try:
        seconds = int(input("Enter seconds to count down: "))
        
        # The actual countdown loop
        for i in range(seconds, 0, -1):
            print(f"Time remaining: {i}s", end="\r")
            time.sleep(1)
            
        print("\nTime's up!")
        
        # Logic to "resume" or exit
        resume = input("Type 'y' to resume or any other key to quit: ").lower()
        if resume != 'y':
            print("Exiting...")
            break # This breaks the outer for loop
            
    except ValueError:
        print("Please enter a number.")