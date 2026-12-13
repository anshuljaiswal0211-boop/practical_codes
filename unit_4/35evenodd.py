num=eval(input("enter number in the list"))
evens=[]
odds=[]
for n in num:
    if n%2==0:
        evens.append(n)
    else:
        odds.append(n)

print("even numbers are",evens)
print("odd numbers are",odds)