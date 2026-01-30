# wap of binary search algorithm in python

# n=int(input("Enter the number of elements in the list: "))
# arr=list(map(int,input().split()))
# arr.sort()
# start=0
# end=n-1
# flag=False
# x=int(input("Enter the element to be searched: "))
# while start<=end:
#     mid=(start+end)//2
#     if arr[mid]==x:
#         flag=True
#         break
#     elif arr[mid]<x:
#         start=mid+1
#     else:
#         end=mid-1
# if flag==True:
#     print("element found at index",mid)
# else:
#     print("element not found")


# n=int(input("Enter the number of elements in the list: "))
# arr=[]
# for i in range(n):
#     arr.append(int(input()))
# arr.sort()
# print("Sorted array is:",arr)
# start=0
# end=n-1
# flag=False
# target=int(input("Enter the element to be searched: "))
# while start<=end:
#     mid=(start+end)//2
#     if arr[mid]==target:
#         flag=True
#         break
#     elif arr[mid]<target:
#         start=mid+1
#     else:
#         end=mid-1
# if flag==True:
#     print("element found at index",mid)
# else:
#     print("element not found")
