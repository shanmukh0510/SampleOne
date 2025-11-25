
prime_list = []

for num in range(1,8):
    count = 0

    for i in range(1,8):
        if num%i==0:
            count=count+1
    if count ==2:
        prime_list.append(num)
        print(num, "is a prime number")
print(prime_list)

