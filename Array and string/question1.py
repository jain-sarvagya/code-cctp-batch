# move all # in front

s=input("Enter the strig: ")
empty=""
for i in s:
    if i=="#":
        empty+=i
        s=s.replace(i,"",1)
print(empty)
print(empty+s)


        