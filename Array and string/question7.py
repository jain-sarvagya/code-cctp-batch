# Find Character Frequencies in Order of Occurrence

# Given string s containing only lowercase characters, the task is to print the characters along with their frequency in the order of their occurrence and in the given format explained in the examples below.

# Examples: 

# Input: s = "geeksforgeeks"
# Output: g2 e4 k2 s2 f1 o1 r1

# Input: str = "elephant"
# Output: e2 l1 p1 h1 a1 n1 t1


# [Naive Approach] Using Nested Loops - O(n^2) Time and O(1) Space
# Traverse through every character and count frequency of it using one more loop inside the main traversal loop. To ensure that we do not have repeated characters in output, check if the character is already seen. If already seen, then ignore the character.

s=input("Enter string: ")
freq={}
for i in s:
    if i not in freq:
        freq[i]=1
    else:
        freq[i]+=1
for i in freq:
    print(i,freq[i])
