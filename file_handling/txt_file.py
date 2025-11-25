
#file = open("text.txt","mode")

#read entire file
file = open(r"C:\Users\shanm\Downloads\long-doc.txt","r")
content = file.read()
print(content)
file.close()

#read line by line

file = open(r"C:\Users\shanm\Downloads\long-doc.txt","r")
for line in file:
    print(line.strip())
file.close()

#write into file

file = open(r"C:\Users\shanm\PycharmProjects\Sample One\empty.txt","w")
file.write("my name is sandana")
file.close()


#append(add to file)

file = open(r"C:\Users\shanm\Downloads\long-doc.txt","a")
file.write("my name is sandana")
file.close()


#best practice
#we dont nned to call close()
#prevents memomry leaks
#cleaner code
with open(r"C:\Users\shanm\Downloads\long-doc.txt","r") as file:
    data = file.read()
    print(data)





