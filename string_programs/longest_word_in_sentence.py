sentence = "Python is easy but powerful"

sentence = sentence.split(" ")
print(sentence)
len_list = []
for word in sentence:
    len_list.append(len(word))
print(len_list)
print(sorted(len_list))
print(max(len_list))



