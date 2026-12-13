string=input("enter a string:")
result=""
for i in range(len(string)):
    if i%3!=0:
        result=result+string[1]
print("Result=",result)