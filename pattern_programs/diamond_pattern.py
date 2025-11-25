"""

      *
    * * *
  * * * * *
* * * * * * *
  * * * * *
    * * *
      *


"""
n = 4

#upper part

for rows in range(1, n+1):
    for spaces in range(1,n-rows+1):
        print(" ", end=" ")
    for stars in range(1,(rows*2)-1+1):
        print("*", end=" ")
    print()

# lower part

for rows in range(1,n):
    for spaces in range(1,rows+1):
        print(" ", end=" ")
    for stars in range(1,(n-rows)*2):
        print("1", end=" ")
    print()



