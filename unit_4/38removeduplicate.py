#method1
num=[10,20,10,10,30,20,40]
unique_num=[]
for n in num:
    if n not in unique_num:
        unique_num.append(n)
print(unique_num)  

#method2
num1=[1,3,4,3,3,2,2]
uniquenum=list(set(num1))
print(uniquenum)