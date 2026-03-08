# Import necessary modules
import random
import time

# Pick a number between 1 and 100
number = random.randint(1, 100)

def intro():
    print("May I ask you for your name?")
    # declaring name variable global so it can be accessed outside the function
    global name
    name = input()  # asks for the name
    print(name + ", we are going to play a game. I am thinking of a number between 1 and 100")

    if (number % 2 == 0):
        x = "even"
    else:
        x = "odd"

    print("\nThis is an {} number".format(x))
    time.sleep(.5)
    print("Go ahead. Guess!")

def pick():
    guessesTaken = 0

    #if the number of guesses is less than 6
    while guessesTaken < 6:
        time.sleep(.25)
        #inserts the place to enter guess
        enter = input("Guess: ")

        #check if a number was entered
        try:
            #stores the guess as an integer instead of string
            guess = int(enter)

            if guess <= 100 and guess >= 1: #if they are in range
                guessesTaken = guessesTaken + 1 #adds one guess each time the player is wrong

                if guessesTaken < 6:
                    if guess < number:
                        print("The guess of the number is too low")
                    elif guess > number:
                        print("The guess of the number is too high")

                    if guess != number:
                        time.sleep(.5)
                        print("Try again")

                #if the guess is right, we are jumping out of the while block
                if guess == number:
                    print("Congratulations! You guessed the number in", guessesTaken, "tries.")
                    break
            else:
                print("Silly Goose! That number isn't in the range!")
                time.sleep(.25)
                print("Please enter a number between 1 and 100")
        except Exception:
            print(f"I don't think that '{enter}' is a number. Sorry")

    if guess != number:
        print('Nope. The number I was thinking of was ' + str(number))

playagain="yes"
while playagain=="yes" or playagain=="y" or playagain=="yes":
    intro()
    pick()
    print("Do you want to play again?")
    playagain = input()