import random

play_again = "y"
while play_again == "y":

    print("=========================================")
    print("|  🐍 Welcome to Python Terminal Game!  |")
    print("=========================================")
    print("")

    name = input("Enter your player name: ")
    if name == "":
        name = "Steve"

    player_hp = 50
    player_max_hp = 50
    enemy_hp = 50
    print("")

    print("-----------------------------------------")
    print("")

    print(f"Hello, {name}! Welcome to the new adventure! You have {player_hp} HP.")
    print("")

    print("-----------------------------------------")
    print("")

    # Story introduction
    print("\n🧙 You're a student in a magical academy where the magic and fantasy exist. 🧙")
    print("You love to figure out the mysterys of your school.")

    # Getting started
    print("One day, you walk around the backyard of the school.")
    print("✨ You see a strange glowing light coming from the forbidden forest. 🌲\n")

    print("What do you want to do?")
    print("1. Investigate the glowing light. 🔍")
    print("2. Ignore it and go back to class. 📚")

    path = input("Choose 1 or 2: ")
    while path != "1" and path != "2":
        print("Please choose 1 or 2.")
        path = input("Choose 1 or 2: ")
        print("")

    if path == "1":
        print("\nYou decide to investigate the glowing light.")
        print("As you enter the forbidden forest, you saw a two different paths.")
        print("One path leads to a dark cave, and the other leads to a strange river.\n")

        print("Which path do you want to take?")
        print("1. Take the path to the dark cave. 🪨")
        print("2. Take the path to the strange river. 🌊")

        path = input("Choose 1 or 2: ")
        while path != "1" and path != "2":
            print("Please choose 1 or 2.")
            path = input("Choose 1 or 2: ")
            print("")

        if path == "1":
            print("\nYou walk into the dark cave.")
            print("As you go deeper, you encounter a huge python snake blocking your way! 🐍\n")
            print("Prepare for battle!\n")

            while player_hp > 0 and enemy_hp > 0:
                print(f"Your HP: {player_hp} | Enemy HP: {enemy_hp}")
                print("Choose your action:")
                print("1. Attack 💥")
                print("2. Defend 🛡️")

                action = input("Choose 1 or 2: ")
                print("")
                while action != "1" and action != "2":
                    print("Please choose 1 or 2.")
                    action = input("Choose 1 or 2: ")

                if action == "1":
                    damage = random.randint(5, 15)
                    enemy_hp -= damage
                    print(f"You attack the python snake and deal {damage} damage! ⚔️")
                    print("")

                elif action == "2":
                    heal = random.randint(5, 10)
                    player_hp += heal
                    if player_hp > player_max_hp:
                        player_hp = player_max_hp
                    print(f"You defend and recover {heal} HP! ❤️‍🩹")
                    print("")

                if enemy_hp > 0:
                    enemy_damage = random.randint(5, 15)
                    player_hp -= enemy_damage
                    print(f"The python snake attacks you and deals {enemy_damage} damage! 🐍")
                    print("")

                if player_hp <= 0:
                    print("You have been defeated by the python snake. Game Over! 💀")
                elif enemy_hp <= 0:
                    print("Congratulations! You have defeated the python snake! 🎉")

        elif path == "2":
            print("\nYou walk towards the strange river.")
            print("As you approach, a mystical water spirit emerges from the river! 💧\n")
            print("The spirit offers you a choice of gifts. 🎁\n")

            print("Choose your gift:")
            print("1. A magical sword. 🗡️")
            print("2. A healing potion. 🧪")

            gift = input("Choose 1 or 2: ")
            while gift != "1" and gift != "2":
                print("Please choose 1 or 2.")
                gift = input("Choose 1 or 2: ")
                print("")

            if gift == "1":
                print("\nYou received a magical sword! Your attack power has increased.")
                print("You thank the water spirit and head back to the academy.")
            elif gift == "2":
                print("\nYou received a healing potion! You can use it to recover HP during battles.")
                print("You thank the water spirit and head back to the academy.")
    else:
        print("\nYou decide to ignore the glowing light and go back to class. 📚")
        print("However, curiosity gets the better of you, and you can't help but wonder what was in the forbidden forest.")
        print("Maybe next time you'll be braver!\n")

    play_again = input("Play again? (y/n): ").lower()
    while play_again != "y" and play_again != "n":
        print("Please type y or n.")
        play_again = input("Play again? (y/n): ").lower()

print("Thank you for playing the Python Terminal Game! Goodbye! 👋")
