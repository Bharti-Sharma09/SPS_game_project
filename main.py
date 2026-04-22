# Importing play function from play_game Module
from play_game import play

def game():
    while True:
        # Display menu option
        print("\nGame Menu")
        print("1. Play Game")
        print("2. Exit")

        choice = int(input("Enter your choice :"))

        if choice == 1:
            play()

        elif choice == 2:
            print("Thanks for playing!")
            break

        else:
            print("Invalid choice")

# Function calling
game()

