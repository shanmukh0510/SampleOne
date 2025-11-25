sentence = "Hello, hello world!"
new_list = []
for i in sentence.lower():
    if i.isalnum():
        new_list.append(i)

print(set(new_list))
print(len(set(new_list)))


