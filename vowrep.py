VOWELS = "AEIOUaeiou"

string = input("input a string: ")
new = ""
for x in range(0,len(string)):
    if string[x] in VOWELS:
        #string = string.replace(x,"@")
        new += "@"
    else:
        new += string[x]

print(new)