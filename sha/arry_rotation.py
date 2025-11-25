arr = [1, 2, 3, 4, 5, 6]
#output = [3, 4, 5, 1, 2]
slice1 = arr[0:2:1]

slice2 = arr[2::1]

print(slice1)
print(slice2)

output = slice2 + slice1
print(output)