"""
    *
   **
  ***
 ****
*****

n=5
    *
   **
  ***
 ****
*****

*
* *
* * *
* * *
* * * *
* * * * *


outer loop 1 ,i = 1
inner space loop 1   " "
inner space loop 2   " "
inner space loop 3   " "
inner space loop 4   " "
inner loop 1   *
inner star loop 1     *
outer loop 2 , i =2
inner space loop 1   " "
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
n=5
# for i in range(1,n+1):
#     for space in range(1,n-i+1):
#         print(" ",end=" ")
#     for j in range(1,i+1):
#         print("*",end=" ")
#     print()

for rows in range(1,n+1):    # outer loop decides number of rows
    for space in range(1,n-rows+1):
        print(" ",end = " ")
    for stars in range(1,rows+1):
        print("*",end = " ")
    print()










