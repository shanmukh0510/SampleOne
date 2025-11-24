numbers = [1,2,2,2,3,4,5,4,5,1,1]

occurance = {}

for num in numbers:
    if num in occurance:
        occurance[num] =occurance[num] + 1 # occurance[num]+=1
    else:
        occurance[num] = 1

print(occurance)

name = "Sandana"
list_name = list(name)
