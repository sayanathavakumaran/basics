string = input("input a string: ")

string = string.strip()

for x in range(len(string)):
    h = len(string)-1
    #print(string[x],string[h-x])
    if string[x] == string[h-x]:
        pass
    else:
        print("this is not a palindrome")
        break
else:
    print("this is a palindrome")