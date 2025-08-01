class student:
   
    dep = "cse ds" #This is a class attribute
    fee = 130000

abhi = student()
abhi.name = "Abhi" # This is an instance attribute
print(abhi.name, abhi.dep, abhi.fee)


sai = student()
sai.name = "Sai"
print(sai.name, sai.dep, sai.fee)

# Here name is instance attribute and 
# fee and dep attributes as they directly belong 
# to the class