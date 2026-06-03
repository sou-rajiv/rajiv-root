import random


roll = random.randint(1, 9)
printf("You rolled a " + str(roll))
guess = int(input("Guess the number you rolled: \n"))

if guess == roll:
    print("You guessed correctly!")
else:    
    print("Sorry, you guessed wrong. The correct number was " )