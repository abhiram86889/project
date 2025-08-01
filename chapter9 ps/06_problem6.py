with open("log.txt") as f:
    content = f.read()
if("python" in content):
    print("yess python is present in log file ")
else:
    print("no python is not present in log file")