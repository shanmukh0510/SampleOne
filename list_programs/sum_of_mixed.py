lst = [1, [2, 3], {"a": 4, "b":[5]}]

total = lst[0] + lst[1][0] + lst[1][1] + lst[2]["a"] + lst[2]["b"][0]

print(total)
