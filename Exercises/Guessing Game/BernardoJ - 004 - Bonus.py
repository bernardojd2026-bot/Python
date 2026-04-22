
# THE GUESSING GAME #


def guessing_game():
    print("Enter the smaller number:", end=" ")
    lower = int(input())
    print("Enter the larger number:", end=" ")
    upper = int(input())
    
    low, high = lower, upper
    attempts = 0
    
    while low <= high:
        guess = (low + high) // 2
        print(f"{low} {high}")
        print(f"Your number is {guess}")
        print("Enter =, <, or >:", end=" ")
        response = input().strip()
        attempts += 1
        
        if response == "=":
            print(f"Hooray, I've got it in {attempts} tries!")
            return
        elif response == "<":
            high = guess - 1
        elif response == ">":
            low = guess + 1
        else:
            print("Invalid input, please enter =, <, or >.")
            attempts -= 1  # Don't count invalid attempts
        
        if low > high:
            print("I'm out of guesses, and you cheated!")
            return

guessing_game()
