n=int(input("enter N:"))
cards=list(map(int,input("enter remaining card numbers:").split()))
expected_sum=n*(n+1)//2
actual_sum=sum(cards)
missing=expected_sum-actual_sum
print(f"missing card = {missing}")