#Frist 
import random
print("Welcome to the Number Guessing Game!")
print("Enter The level you Want: ","\n1:Easy (10 chances) \n2:Medium (5 chances) \n3:Hard (3 chances)")
print("=="*50)
choice = int(input("Select number of level:"))
if choice == 1:
    print("Great! You have selected the Easy difficulty level.")
elif choice == 2:
    print("Great! You have selected the Medium difficulty level.")
else:
    print("Great! You have selected the Hard difficulty level.")

x = random.randint(1,100)
print(x)
if choice == 1:
    count = 10
elif choice == 2:
    count = 5
else:
    count = 3
attempts = 0
for i in range(1,count+1):
    gess = int(input("Enter Your Guess: "))
    attempts += 1
    if x == gess:
        print(f"Congratulations! You guessed the correct number in {attempts} attempts.")
    elif gess > x :
        print(f"Incorrect! The number is less than {gess}")
    elif gess < x:
        print(f"Incorrect! The number is greater than {gess}")
    else :
        print("You Don't have attempts ")



