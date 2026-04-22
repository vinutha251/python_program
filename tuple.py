a=(1,65,87,65,64,884,"akash")
print(type(a))

# a[0]=90  #tuple is immutable like string
print(a)

# methods in tuple
n=a.count(65)# gives the how many times 65 repeated here
print(n)
repeat=a*2
print(repeat)
print(1 in a) #boolean
print(len(a))