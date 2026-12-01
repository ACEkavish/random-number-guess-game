import random
no=random.randint(1,100)
g=0
while g!=no:
    g=int(input("Guess the number between 1 and 100: "))
    if g<no:
        print("Too low! Try again.")
    elif g>no:
        print("Too high! Try again.")
print("Congratulations! You guessed the number.")