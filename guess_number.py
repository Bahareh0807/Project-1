import random
print("=== guess number game ===")
play_again = "y"
while play_again == "y":
    secret_number = random.randint(1, 100)
    max_attempts = 5
    attempts = 0
    won = False
    print("\n enter a number from 1 to 100.")
    print("YOu have 5 attempts.")
    while attempts < max_attempts:
        try:
            guess = int(input("\n Your number: "))
            if guess < 1 or guess > 100:
                print("Invalid input. Please Enter a number between 1 to 100 : ")
                continue
        except ValueError:
            print("Invelid input. Please enter an Integer number : ")
            continue
        attempts += 1
        remaining = max_attempts - attempts
        print(f"attempt number {attempts} of {max_attempts}")
        print(f"Remaining attempts: {remaining}")
        if guess == secret_number:
            print("Well done! You guess the number")
            won = True
            if attempts == 1:
                print("Level : Legendry")
            elif attempts == 2:
                print("Level : Excellent")
            elif attempts == 3:
                print("Level : Good")
            elif attempts == 4:
                print("Level : Not Bad")
            else:
                print("Level : You Were Lucky!")
            break
        difference = abs(guess - secret_number)
        if guess < secret_number:
            print("Enter a bigger number: ")
        else:
            print("Enter a smaller number: ")
        if difference <= 5:
            print("You're so close!")
        elif difference <= 15:
            print("Close but still a bit far!")
        else:
            print("You're too far!")
    if not won:
        print("\n Your chances are over!")
        print("Unfortunately you lost!")
        print(f" the secret number was :{secret_number}")
    while True:
        play_again = input("\n Do you want to play again? (y/n): "
        ).strip().lower()
        if play_again == "y" or play_again == "n":
            break
        print("Please only enter y or n")
print("\n THank you for playing our game!")
