name = "Sandana"

reversed_string = name[::-1]

print(reversed_string)

rev_string = ""
for char in name:
    rev_string = char + rev_string
    #rev_string = S + "" = S 1st iteration
    #rev_string = a + S = aS 2nd iteration
    #rev_string = n +aS

print(rev_string)




