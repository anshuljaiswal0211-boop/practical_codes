stored_pin="1234"
pins=["0000","1111","1212","1234"]
index=0
while pins[index]!=stored_pin:
    print("incorrect PIN")
    index+=1
print("PIN verified")