"""
You are given a cubic dice with 6 faces. All the individual faces have a number printed on them.
The numbers are in the range of 1 to 6, like any ordinary dice. You will be provided with a face
 of this cube, your task is to guess the number on the opposite face of the cube.

In a normal 6-faced dice, 1 is opposite to 6, 2 is opposite to 5, and 3 is opposite to 4.
Hence, a normal if-else-if block can be placed
"""

def oppositeFaceDice(n):
    if n==1:
        return 6
    elif n==2:
        return 5
    elif n==3:
        return 4
    elif n==4:
        return 3
    elif n==5:
        return 2
    else:
        return 1

print(oppositeFaceDice(6))
print(oppositeFaceDice(5))
print(oppositeFaceDice(4))
print(oppositeFaceDice(3))
print(oppositeFaceDice(2))
print(oppositeFaceDice(1))

