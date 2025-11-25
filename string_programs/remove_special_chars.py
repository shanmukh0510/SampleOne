s = "he@llo#123"
s1 = ""
for i in s:
    if i.isalnum():
        s1 += i
    else:
        s1 += ""
print(s1)


