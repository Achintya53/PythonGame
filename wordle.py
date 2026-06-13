import random

print("Welcome to wordle")
wordlist=["HELLO","WORLD","CODES","GAMER"]
word = random.choice(wordlist)

cr = 0
cp = 0
flag=False

while (flag!=True): 
    a = input("Enter your word")
    for i in range (len(a)):
        if word[i]==a[i]:
            cp+=1
#    for j in range (5):
        if a[i] in word and a[i]!=a[i-1]:
            cr+=1
        
    print("Correct Alphabet",cr)
    print("Correct Place",cp)

    if word != a:
        cr = 0
        cp = 0
        continue;

    if word == a:
        print("Congratulations! You have guessed the word correctly")
        flag = True
        break;
    else:
        continue;
