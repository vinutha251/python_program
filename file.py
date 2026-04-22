with open("file.txt", "r") as f:
    data = f.read()
    print(data)

s = "heyy glad to hear that\n"

with open("file.txt", "w") as f:  #u dont have to explicitly close the file
    f.write(s)
print("\n")  
s = "i love doing python\n"

f = open("file.txt", "a")
f.write(s)
f.close()