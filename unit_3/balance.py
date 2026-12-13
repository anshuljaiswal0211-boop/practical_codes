balance=5000
print("1-balance 2-withdraw 3-deposit 4-exit")
choice=input("choice:")
if choice=="1":
    print("Balance:",balance)
elif choice=="2":
    amount=int(input("amount:"))
    if 0<amount<=balance:
        balance-=amount
        print("Balance:",balance)
    else:
        print("invalid amount")
elif choice=="3":
    amount=int(input("enter amount"))
    if amount>0:
        balance+=amount
        print("Balance:",balance)
    else:
        print("invalid amount")
elif choice=="4":
    print("good bye")
else:
    print("invalid choice")