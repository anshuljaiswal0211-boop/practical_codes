number=list(map(int,input("enter number:").split()))
current=1
maximum=1

for i in range (1, len(number)):
    if number [i]==number[i-1]:
        current+=1
    else:
        current=1
    maximum=max(maximum,current)
print("widest fragment=", maximum)