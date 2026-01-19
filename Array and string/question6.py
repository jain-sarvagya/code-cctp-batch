# Bubble sort implementation in Python

n=[64, 34, 25, 12, 22, 11, 90, 1]
for i in range(len(n)):
    for j in range(i + 1, len(n)):
        if n[i]>n[j]:
            # n[i],n[j]=n[j],n[i]
            temp=n[i]
            n[i]=n[j]
            n[j]=temp
print("Sorted array is:",n)


