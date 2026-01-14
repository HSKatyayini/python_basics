from turtle_demo import left

print('''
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
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/[TomekK]
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
choice1=input('You are at a crossroad,where do you want to go?Type "left" or "right."').lower()
if choice1=="left":
    choice2=input('you\'ve come to a lake.There is an island in the middle of the lake.'
                  'Type "wait" for a boat or Type "swim" to swim across').lower()
    if choice2=="wait":
        choice3=input("You arrive at the island unharmed."
                      "There is an house with 3 doors.one red,"
                      "one yellow,one blue."
                      "Which colour do you choose?").lower()
        if choice3=="yellow":
            print("Congratulations, you find the treasure and you win.")
        else:
            print("Sorry you have to go first.")
    else:
        print("You got attacked by an angry trout.Game over!")

else:
    print("You fell in to a hole.Game over.")