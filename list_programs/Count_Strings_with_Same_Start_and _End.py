#Count Strings with Same Start and End
List = ['abc', 'xyz', 'aba', '1221']

# print(List[0])
# count = 0
# lis1 = List[0]   # lis1 = abc
#
# print(lis1[0])
# print(lis1[-1])
#
# if lis1[0] == lis1[-1]:
#     count = count + 1
# print(count)


count = 0
for i in List:
    if i[0] == i[-1]:
        count += 1
print(count)


