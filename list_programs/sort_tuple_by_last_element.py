num = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
      # 0          1      2      3      4
      # [0]
# print(num[0])
# print(num[0][0])
# print(num[0][1])
#
# print(num[1])
# print(num[1][0])

# print(len(num))

sorted_list = []
for i in range(1, len(num)+1):
    smallest = num[0]
    for item in num:
        if item[1] < smallest[1]:
            smallest = item
    sorted_list.append(smallest)
    num.remove(smallest)
print(sorted_list)



































