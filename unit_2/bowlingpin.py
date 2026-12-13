N=10
pins=["i"]*N
for i in range(3,6):
    pins[i-1]="."
for i in range (7,10):
    pins[i-1]="."
print("".join(pins))