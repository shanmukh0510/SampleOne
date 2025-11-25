s = "I have 2 apples and 5 mangoes"
numbers = []
letters = []
for i in s:
    if i.isdigit():
        numbers.append(int(i))
    else:
        letters.append(i)

print(numbers)
print(letters)
letters = " ".join(letters)
print(letters)

letters = letters.replace(" ","")
print(letters)
