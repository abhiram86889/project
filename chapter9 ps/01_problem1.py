a = open("poem.txt", "r")
result = a.read()
if("twinkle" in result):
    print("The word Twinkle is present in the result")
else:
    print("The word Twinkle is not present in the result")
a.close()