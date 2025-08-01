def generateTable(a):
    table = ""
    for i in range(1, 11):
        table += f"{a} X {i} = {a*i}\n"
    
    with open(f"tables/table_{a}", "w") as f:
        f.write(table)


for i in range(2, 21):
    generateTable(i)

