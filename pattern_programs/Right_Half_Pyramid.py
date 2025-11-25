"""
*
**
***
****
*****
"""
n=5
# for i in range(1,n+1):   # outer loop , row dedicated 5
#     for j in range(1,i+1): #inner loop
#         print("*",end=" ")
#     print()



for i in range(1,n+1):        #outer loop
    for j in range(1,i+1):
        print("1",end = " ")
    print()



"""
*
* *
* * *
* * * 
* * * *
* * * * *
n=5

outer loop 1 ,i = 1
inner loop 1   *
outer loop 2 , i =2
inner loop 1   *
inner loop 2   *
outer loop 1   i =3
inner loop 1   *
inner loop 2   *
inner loop 3   *
outer loop 1   i =4
inner loop 1   *
inner loop 2   *
inner loop 3   *
inner loop 4   *
outer loop 1   i =5
inner loop 1   *
inner loop 2   *
inner loop 3   *
inner loop 4   *
inner loop 5   *

"""


