h1=int(input("enter hour1:"))
m1=int(input("enter minute1:"))
s1=int(input("enter second1:"))

h2=int(input("enter hour2:"))
m2=int(input("enter minute2:"))
s2=int(input("enter second2:"))

t1=h1*3600 + m1*60 + s1
t2=h2*3600 + m2*60 + s2

difference=t2-t1

print(f"the differnce between time is {difference}")