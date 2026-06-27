string = input("input a string: ")
rev = ""
num = len(string)

for x in range(num-1,-1,-1):
    rev += string[x]

print(rev)

#reverses a string
print(string[::-1])