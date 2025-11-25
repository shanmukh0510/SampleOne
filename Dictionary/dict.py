"""
unique keys
using key we do delete ,update, retrive
dicts are mutable

"""

my_dict = {
    "name" : "John",
    "role"  : "data analyst",
    "experience" : 3,
    "skills" : ["python","java","sql"]

}

print(my_dict["name"])
print(my_dict["role"])
print(my_dict["experience"])
print(my_dict["skills"])

my_dict["city"] = "New York"
my_dict["age"] = 35

print(my_dict)

print(my_dict.keys())
print(my_dict.values())

print(my_dict.items())

for key in my_dict.keys():
    print(key)
for value in my_dict.values():
    print(value)




