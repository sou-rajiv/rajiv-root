import random
# This is the example for function , def is the finction declaration keyword. 
# f - in python is used for string formatting.



def roll_dice():
    roll = random.randint(1,6) + random.randint(1,6)
    return roll

def main():
    player1_rol = input ( "Player 1, enter your name: \n ")
    Player2_rol2 = input ( "Player 2, enter your name: \n ")

    

    roll1 = roll_dice()
    roll2 = roll_dice()

    print (f" {player1_rol} rolled a {roll1} and {Player2_rol2} rolled a {roll2}.")

    if (roll1 > roll2):
        print (player1_rol ," Winds ")
    elif (roll2 > roll1):
        print (Player2_rol2 ," Winds ")
    else:
        print (" It's a tie! Roll again! ")   

main()