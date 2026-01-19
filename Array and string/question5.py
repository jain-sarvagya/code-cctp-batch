# Longest common prefix

# Write a function to find the longest common prefix string amongst an array of strings.

# If there is no common prefix, return an empty string "".

 

# Example 1:

# Input: strs = ["flower","flow","flight"]
# Output: "fl"
# Example 2:

# Input: strs = ["dog","racecar","car"]
# Output: ""
# Explanation: There is no common prefix among the input strings.
 

# Constraints:

# 1 <= strs.length <= 200
# 0 <= strs[i].length <= 200
# strs[i] consists of only lowercase English letters if it is non-empty.

strs=eval(input("enter the list of strings: "))
prefix = min(strs, key=len)
need=len(strs)
count=0
result=""
while(need!=count):
    count=0
    for i in strs:
        if prefix ==i[0:len(prefix)]:
            count+=1
    result=prefix
    prefix=prefix[0:len(prefix)-1]
if(need==count):
    print(result)
else:
    print("")


    
