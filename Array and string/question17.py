# Valid Anagram

# Given two strings s and t, return true if t is an anagram of s, and false otherwise.

# # Example 1:
# Input: s = "anagram", t = "nagaram"
# Output: true

# # Example 2:
# Input: s = "rat", t = "car"
# Output: false

s="rat"
t="car"
freq_s={}
for i in s:
    if i in freq_s:
        freq_s[i]+=1
    else:
        freq_s[i]=1
for i in freq_s:
    print(i,freq_s[i])
print("-----")
freq_t={}
for i in t:
    if i in freq_t:
        freq_t[i]+=1
    else:
        freq_t[i]=1
for i in freq_t:
    print(i,freq_t[i])

if freq_s==freq_t:
    print("true")
else:
    print("false")