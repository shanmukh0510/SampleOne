nested_list = [[1,2],[3,4],5]

print(nested_list[0])
print(nested_list[1])
print(nested_list[2])
nested_list= nested_list[0]+nested_list[1]+[nested_list[2]]
print(nested_list)
