# Create a number guessing game with limited attempts.

number = 5
attempts=3

print("start the game")
print("Guess the number between the 1 to 10 ")
print("you have only 3 attempts to guess the number")
while attempts > 0:
    guess =int(input("enter the guess number : "))

    if guess == number:
        print(" you guess the correct number ",number)
        break

    elif guess < number:
        print("number is low")
    else:
        print("number is high")

    attempts -= 1
    print(attempts," number of attempts left")

if attempts == 0:
    print("sorry!! game is over !! The correct number was :",number)   