# Remove Duplicates from List

a = [10, 20, 30, 20, 10, 50, 60, 40, 80, 50, 40]

#print(set(a))
b = []
for i in a:
    if i not in b:
        b.append(i)
print(b)


