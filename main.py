print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")






stage1 = input("Let's start the game. Do you want to go left or right?")
if stage1 == "left":
    print("Congratulations! You successfully passed the stage 1")

    stage2 = input("D you want to wait or swim?")
    if stage2 == "wait":
        print("Congratulations! You successfully passed the stage 2")

        stage3 = input("Which door do you want to go? Red, Yellow or Blue?")
        if stage3 == "yellow":
            print("Congratulations! You won the treasure")
        elif stage3 == "red":
            print("You are burned by fire. Game Over")
        elif stage3 == "blue":
            print("Unfortunately, you are eaten by beast. Game Over")
        else:
            print("Game over")

    elif stage2 == "swim":
        print("You are attacked by the sharks. GAME OVER")

else:
    print("Sorry, you failed the stage 1 and fall into a hole")

