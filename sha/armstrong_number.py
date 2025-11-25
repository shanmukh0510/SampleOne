#check number is armstrong

n = int(input("Enter a number: "))
sum_of_numbers = 0
for i in str(n):
    sum_of_numbers = sum_of_numbers + int(i) ** 3
if sum_of_numbers == n:
    print("n is palindrome")
else:
    print("n is not palindrome")


