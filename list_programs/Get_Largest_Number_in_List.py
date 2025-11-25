from sha.largest_num_in_arry import max_num

num_list = [1, 2, -8, 0]

#print(max(num_list))
max_num = num_list[0]

for num in num_list:
    if num < max_num:
        max_num = num
print(max_num)


