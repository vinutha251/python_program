m1=int(input("enter marks:"))
m2=int(input("enter marks:"))
m3=int(input("enter marks:"))
# check for total percentage
total_percentage=(100*(m1+m2+m3))/300
if(total_percentage>=40 and m1>33 and m2>33 and m3>33 ):
    print("u r passed",total_percentage)
else:
    print("u r fail,try next year!",total_percentage)
