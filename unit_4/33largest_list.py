#method1
list1=[1,2,3,89,90]
largest=list[0]
for n in list1:
    if n>largest:
        largest=n
print("largest num is",largest)

#method2
list2=[12,56,66,96,55]
list2.sort()
print(list2[-1])

#method3
list3=eval(input("enter numbers in the list:"))
print(max(list3))

#isme user input bracket mei dalna rehta
#ex:[1,,3,4]