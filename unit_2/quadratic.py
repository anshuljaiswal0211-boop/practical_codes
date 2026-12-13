#root of quadratic equation : ax^2+bx+c=0
import math

a=float(input("enter coefficient a:"))
b=float(input("enter coefficient b:"))
c=float(input("enter coefficient c:"))

D=b**2 - 4*a*c

if D>0:
    root_1=(-b+math.sqrt(D))/(2*a)
    root_2=(-b-math.sqrt(D))/(2*a)
    print("the real roots are root_1 and root_2")
