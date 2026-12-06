print(r'''
                 |    |    |
                )_)  )_)  )_)
               )___))___))___)\
              )____)____)_____)\\
            _____|____|____|____\\\__
   ---------\                   /---------
     ^^^^^ ^^^^^^^^^^^^^^^^^^^^^
       ^^^^      ^^^^     ^^^
          ^^^^      ^^^

                                  _  _
                                 (_\/_)
                                   ||
                     .-""""-.      ||
                    /        \     ||
                   /  TREASURE\    ||
                  /    ISLAND  \   ||
         ________/______________\__||______
        ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
          ~~~~      ~~~~~~       ~~~~~
''')

print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")

choice1 = input(
    'You are at a crossroads. Where do you want to go?\n'
    'Type "left" or "right": '
).lower()

if choice1 == "left":

    choice2 = input(
        'You have reached a lake. There is an island '
        'in the middle of the lake.\n'
        'Type "wait" to wait for a boat.\n'
        'Type "swim" to swim across: '
    ).lower()

    if choice2 == "wait":

        choice3 = input(
            "You arrive at the island unharmed.\n"
            "There is a house with three doors.\n"
            "One red, one yellow and one blue.\n"
            "Which colour do you choose? "
        ).lower()

        if choice3 == "red":
            print("It's a room full of fire. Game Over.")

        elif choice3 == "yellow":
            print("You found the treasure! You Win!")

        elif choice3 == "blue":
            print("You enter a room of beasts. Game Over.")

        else:
            print("Game Over.")

    else:
        print("You got attacked by an angry trout. Game Over.")

else:
    print("You fell into a hole. Game Over.")