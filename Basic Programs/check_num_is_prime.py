#check number is prime

count = 0
for num in range(1, 100 + 1):  # outer loop

    for i in range(1, num + 1):  # inner loop
        if num % i == 0:
            count = count + 1

    if count == 2:
        print("its a prime number")
    else:
        print("its a not prime number")
