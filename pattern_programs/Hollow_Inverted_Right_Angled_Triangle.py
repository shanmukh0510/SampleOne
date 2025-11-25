"""

* * * *
*   *
* *
*


"""

n=4
for i in range(1,n+1):
    for j in range(1,(n-i)+2):
        if i==2 and j==2:
            print(" ", end=" ")
        else:
            print("*",end=" ")
    print()
