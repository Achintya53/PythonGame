import random
print("Welcome to guess the number game")
#This is a number guessing game to guess the number from 1-100
num = random.randrange(1,100)
guess=int
tries=0
while guess!=num:
    guess=int(input("Enter you guess"))
    if guess==num:
        print("Correct Number")
        tries+=1
    elif guess>num:
        print("Number is less than",guess)
        tries+=1
    else:
        print("Number is more than the",guess)
        tries+=1

print("It took you",tries,"tries")

