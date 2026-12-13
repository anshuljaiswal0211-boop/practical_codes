a={1,2,3,4}
b={3,4,5,6}

a.add(7)
print(a)

a.remove(2)
print(a)

b.discard(5)
print(b)

a.update(b)
print(a)

print(a.union(b))

print(a.intersection(b))

print(a.difference(b))

print(a.symmetric_difference(b))

print(a.isdisjoint(b))