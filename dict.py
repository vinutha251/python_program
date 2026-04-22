marks={
    "vinutha":99,
    "akash":56,
    "key":"values",
    5:56
    
}
# d={}  empty dictionary
print(marks)
print(marks["vinutha"])#returns error if the key is not present
print(marks[5])


# methods in dictionary

print(marks.items())
print(marks.keys())

print(marks)
print(marks.get("vinu"))#prints none if key is not present
print(marks.clear())