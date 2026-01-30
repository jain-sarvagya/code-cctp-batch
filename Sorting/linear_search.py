# wap for linear search algorithm in python

# n=int(input("Enter the number of elements in the list: "))
# arr=list(map(int,input().split()))
# x=int(input("Enter the element to be searched: "))
# flag=False
# for i in range(n):
#     if arr[i]==x:
#         flag=True
#         break
# if flag==True:
#     print("element found at index",i)
# else:
#     print("element not found")


# n=int(input("Enter the number of elements in the list: "))
# arr=[]
# for i in range(n):
#     arr.append(int(input()))
# x=int(input("Enter the element to be searched: "))
# flag=False
# for i in range(n):
#     if arr[i]==x:
#         flag=True
#         break
# if flag==True:
#     print("element found at index",i)
# else:
#     print("element not found")

# peak element in an array

n=int(input("Enter the number of elements in the list: "))
arr=[]
for i in range(n):
    arr.append(int(input()))
mxx=arr[0]
for i in arr:
    if i>mxx:
        mxx=i
print("peak element is:",mxx)
