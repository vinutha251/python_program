n="vinutha yadav"
nshort=n[:4]#start from index 0 all the way till 3, excluding 3
print(nshort)
a=len(n)
print(a)
b=n[-4:-1]
print(b)
print(len(b))
print(n.endswith("the"))
print(n.startswith("vin"))
print(n.capitalize())#Capitalizes only first letter of whole string.
print(n.title())#Capitalizes first letter of each word.
print(n.lower())
print(n.upper())
print(n.swapcase())#Upper → lower, lower → upper.
print(n.casefold())#Stronger version of lower() (used for comparisons).
print(n.find("y"))#Returns index of first match.
print(n.count("y"))#Counts occurrences.
print(n.isalnum())# both alphabets and numbers
print(n.isdigit())
print(n.isalpha())
print(n.replace("yadav","kohli"))