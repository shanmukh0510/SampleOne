import json

# Reading JSON #

with open(r"C:\Users\shanm\Downloads\sample1.json","r") as file:
    data = json.load(file)
    print(data)


# Writing JSON #

data = {"name":"John","age": 30}

with open("employees.json","w") as file:
    json.dump(data,file,indent=4)



