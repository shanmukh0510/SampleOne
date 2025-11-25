# basic syntax
# [expression for item in iterable]

numbers=[1,2,3,4,5,6,7,8,9,10]
squares= [i*i for i in numbers]
print(squares)




"""
squares = []
for i in numbers:
    j=i*i
    squares.append(j)
print(squares)

"""

number = [10,20,15,25]
even_numbers = [i for i in numbers if i%2==0]
print(even_numbers)


