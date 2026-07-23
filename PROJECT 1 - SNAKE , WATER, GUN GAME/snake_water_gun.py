'''
-1 for snake 
1 for water 
0 for gun

Snake drinks water → Snake wins.

Gun shoots snake → Gun wins.

Water rusts gun → Water wins.

If both choose the same thing → It's a draw.

'''
import random

computer = random.choice([-1,1,0])

print("Let's play snake ,water and gun!\n")

youstr = input("Enter your choice in (s,w,g) : ")
youdict = {'s' : -1,'w' : 1 ,'g' : 0}
reversedict = {-1 : 'Snake', 1: 'Water', 0:'Gun'}

you = youdict[youstr]

print(f"You chose {reversedict[you]}")
print(f"Computer chose {reversedict[computer]}")

if(computer == you):
    print("its a draw, better luck next time")

else:
    if(computer == -1 and you == 1):
        print('YOU LOSS!')
    elif(computer == -1 and you == 0):
        print('YOU WIN!')
    elif(computer == 1 and you == 0):
        print('YOU LOSS!')
    elif(computer == 1 and you == -1):
        print('YOU WIN!')
    elif(computer == 0 and you == -1):
        print('YOU LOSS!')
    elif(computer == 0 and you == 1):
        print('YOU WIN!')

    else:
        print("Something went wrong!\nTry again!!")

    