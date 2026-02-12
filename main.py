import random
rand_int = random.randint(1,100)
mode = 0
tries = 0
Guessed = False
best_score = 11
games_played = 0
average_tries = 0
losses = 0
wins = 0
total_tries = 0
over = 0

def guessf(guess):
    global best_score
    global tries
    global Guessed #to allow the fuction to modify the variables
    global games_played
    global average_tries
    global losses
    global wins
    global total_tries
    tries += 1
    diff = abs(guess - rand_int)
    if diff <= 5 and diff != 0:
        print(f"You're very close! The number you're off by: {diff}.")
    elif diff <= 10  and diff != 0:
        print("You're close!")
    elif guess > rand_int:
        print("Your guess is HIGHER than the chosen number.")
    elif guess < rand_int:
        print("Your guess is LOWER than the chosen number.")
    elif guess == rand_int:
        total_tries += tries
        games_played += 1
        if games_played == 1:
            average_tries = tries
        else:
            average_tries = total_tries/games_played
        wins += 1
        print("Your guess is the chosen number.")
        print("Congrats! you PASSED!")
        print(f"You took {tries} tries.")
        print(f"The chosen number was {rand_int}.")
        print(f"Your average tries is now {average_tries}.")
        print(f"Losses: {losses}")
        print(f"Wins: {wins}")
        if tries < best_score:
            best_score = tries
            print(f"Congrats! You have a new best score in this sitting! It's {tries}.")
        Guessed = True
        replay() #ohhhhh here's the problem soo this replay happens before the main function one so when the interpreter pointer or whatever its called returns to the main loop it runs it again
def main(): #2nd main function
    global wins 
    global losses
    global Guessed
    global games_played
    global average_tries
    global over
    global total_tries
    print("Guessing Game:")
    print("I have chosen a random digit from 1 to 100.")
    print("Your task is to find that number using hints!")
    while not Guessed and tries <= 10: #while guess is not true ie false and tries are less than or equal to 10 the code below runs
        try:
            guess = int(input("Enter your guess: ")) # main statement loo[]
        except ValueError:
            print("Enter a valid integer") #after this the code as nowhere to bo so it checks the loop value again; this acts as failsafe if user enter wrong input
        else: #if no value error then continue
            if guess > 100 or guess < 1: # to see if the integer is between 1 and 100
               print("Enter a number between 1 and 100 only!")
            else: #else continue flow and check the guess
                guessf(guess)
    if tries == 11 and over != 1:
        games_played += 1
        losses += 1
        total_tries += 10
        print("You took more than 10 tries!") #after the while loop because of guessf incrementing 1 to tries every time it is called
        average_tries = total_tries/games_played
        print(f"The chosen number was {rand_int}.")
        print(f"Your average tries is now {average_tries}.")
        print(f"Losses: {losses}")
        print(f"Wins: {wins}")
        replay()
def replay():
    while True:
        global rand_int
        global Guessed
        global tries
        global over
        choise = str(input("Do you want to play this game again?(y/n)"))
        if choise == "y": #if choice yes then reset everything and run the main loop again; seems hazardous but well nevermind
            rand_int = random.randint(1,100)
            Guessed = False
            tries = 0
            main()
            break
        elif choise == "n":
            over = 1
            break
        else:
            print("Enter valid option(y/n).")
if __name__ == "__main__":
    main() #1st name is __main__ as this is the file being run

#log 1: so it turn out the bug causing the program to repeat again and again if the user wanted to leave was just because well i dont really know but the 10 tries one only run at 11 tries is a clever one i think i know its not its dumb but whatever.