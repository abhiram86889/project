
'''
1 for snake
-1 for water
0 for gun
'''
computer = -1
youstr = int(input("Enter your choice: "))
youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}
you = youDict[youstr]

print(f"computer chose {reverseDict[you]}\n computer chose {reverseDict[computer]}")

if(computer == you):
    print("Its a draw")
else:

    if(computer ==-1 and you ==1):
        print("You win!")

    elif(computer ==-1 and you == 0):
        print("You Lose!")

    if(computer ==1 and you == -1):
        print("You Lose!")

    elif(computer ==1 and you == 0):
        print("You win!")

    if(computer ==0 and you == -1):
        print("You win!")

    elif(computer ==0 and you == 1):
        print("You Lose!")

    else:
        print("Something went wrong")