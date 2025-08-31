import random
import sys
import os
import time

def screen():
    os.system("cls" if os.name == "nt" else "clear")

def menu():
    time.sleep(3)
    screen() 
    print("\n 🎮 ==== Number Guessing Game ==== 🎮")
    print("𝟙. PᄂΛY GΛMΣ ︻╦̵̵̿╤─ ҉~•")
    print("𝟚. Vιҽɯ Sƚαƚʂ")
    print("𝟛. ▁▂▄▅▆▇█ ΣXIƬ █▇▆▅▄▂▁")

def user_choice():
    invalid_number = 0
    while True:
        choice = input("Enter your choice (1-3): ")
        if choice in ['1', '2', '3']:
            return choice
        else:
            invalid_number += 1
            if invalid_number == 1:
                print("So you can't read Huh?. Please enter 1, 2, or 3.")
            elif invalid_number == 2:
                print("Dude, seriously? It's just 1, 2, or 3. Try again.")
            elif invalid_number > 2:
                print("Dude You don't deserve to play this game. BYE and don't ever come back here.")
                sys.exit("Haha Jokes on you... I win!!")

def user_guess():
    invalid_number = 0
    while True:
        try:
            guess = int(input("Enter your guess (1-100): "))
            if 1 <= guess <= 100:
                return guess
            else:
                print("Dudee Come On. Out of range! Please enter a number between 1 and 100.")
        except ValueError:
            invalid_number += 1
            if invalid_number == 1:
                print("So you can't read Huh?. Please enter numbers between the given range.")
            elif invalid_number == 2:
                print("Invalid input. And you thought you were Einstein!! You don't even know what numbers are!!! Please enter a valid integer.")
            elif invalid_number > 2:
                print("Dude You don't deserve to play this game. BYE and don't ever come back here.")
                sys.exit("Haha Jokes on you... I win!!")

def main():
    games_played = 0
    best_score = None

    while True:
        menu()
        choice = user_choice()

        if choice == '1':
            attempts = play()
            games_played += 1
            if best_score is None or attempts < best_score:
                best_score = attempts
        elif choice == '2':
            view_stats(games_played, best_score)
        elif choice == '3':
            print("Thanks for playing! Goodbye!")
            break

def play():
    number_to_guess = random.randint(1, 100)
    attempts = 0

    print("\nA random number between 1 and 100 has been picked. Try to guess it!")

    while True:
        
        guess = user_guess()
        difference = abs(guess - number_to_guess)
        attempts += 1

        if guess < number_to_guess:
            if difference > 15:
                print("Ice Cold Death Too low!!")
            elif difference in [10,11,12,13,14,15]:
                print("Hmm Low But Still Ice" )
            else:
                print("Low But close. Are you Akinator!! How did you know?")
        elif guess > number_to_guess:
            if difference > 15:
                print("Ice Cold Death Too High!!")
            elif difference in [10,11,12,13,14,15]:
                print("Hmm High But Still Ice" )
            else:
                print("High But close. Are you Akinator!! How did you know?")
        else:
            print(f"🎉 Correct! The number was {number_to_guess}. You guessed it in {attempts} attempts.")
            return attempts  

def view_stats(games_played, best_score):
    print("\n ==== Game Stats ====")
    print(f"Games Played: {games_played}")
    if best_score is not None:
        print(f"Best Score (fewest attempts): {best_score}")
    else:
        print("No games played yet.")
        print("Come on! You can do better than this!")
main()