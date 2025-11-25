numbers = [4,2,3,2,1,3,5,5,7,8,9]

occurence ={}

for i in numbers:
    if i in occurence:
        occurence[i]+=1
    else:
        occurence[i]=1

print(occurence)

print(list(occurence.keys())[0])

print(occurence.keys())

print(occurence.values())

print(occurence.items())



