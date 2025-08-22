# Guess_the_number
import random
guess_the_number= random.randint(0, 50)

while True:
 number= int(input("Enter your guessing number:"))

 if number> guess_the_number:
   print("Too high!! Try again")

 elif number < guess_the_number:
   print("Too low!! Try again")

 else:
   print("Good job !! You guessed the right number.")
   break
