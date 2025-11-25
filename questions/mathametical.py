"""
Question: Write a program which will find all such numbers which are divisible by 7
but are not a multiple of 5, between 2000 and 3200 (both included). The numbers
obtained should be printed in a comma-separated sequence on a single line
"""
divisible_by_7 = []
for i in range(2000, 3201):
    if i % 7 == 0:
        divisible_by_7.append(i)
print(divisible_by_7)
new_list = []
for i in divisible_by_7:
    if i % 5 != 0:
        new_list.append(i,)
print(new_list)
print(len(new_list))


print(len(divisible_by_7))