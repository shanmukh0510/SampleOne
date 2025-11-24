name ="Sandana"

rev_name = name[::-1]
print(rev_name)

if name == rev_name:
    print("its palindrome")

else:
    print("not palindrome")


def check_palindrome(name):
    

    reversed_name = name[::-1]

    if name == reversed_name:
        print("its palindrome")

    else:
        print("not palindrome")
check_palindrome("Sandana")
check_palindrome("madam")


