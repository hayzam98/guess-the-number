import random

def play_game(min_num=1, max_num=10):
    secret_number = random.randint(min_num, max_num)
    attempts = 0
    
    print(f"Guess the number between {min_num} and {max_num}!")
    
    while True:
        try:
            guess = int(input("Your guess: "))
            attempts += 1
            
            if guess < secret_number:
                print("Higher...")
            elif guess > secret_number:
                print("Lower...")
            else:
                print(f"Correct! You got it in {attempts} attempts")
                break
        except ValueError:
            print("Please enter a valid number")

if __name__ == "__main__":
    play_game()
