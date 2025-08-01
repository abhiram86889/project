m1 = int(input("Enter the marks 1: "))
m2 = int(input("Enter the marks 2: "))
m3 = int(input("Enter the marks 3: "))
# check for total percentage
total_percentage = (100*(m1 + m2 + m3))/300
if(total_percentage >= 40 and m1>33 and m2>33 and m3>33):
    print("your are pass:",total_percentage)
else:
    print("you are failed, try next year:",total_percentage)