# third maximum number in a list

n=int(input("Enter number of elements: "))
nums=[]
for i in range(n):
    ele=int(input())
    nums.append(ele)
nums=sorted(set(nums))
if len(nums)>=3:
    print(nums[-3])
else:
    print(nums[-1])