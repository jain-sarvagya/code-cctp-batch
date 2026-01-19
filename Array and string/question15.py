# valid parenthesis

# Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.

# An input string is valid if:

# Open brackets must be closed by the same type of brackets.
# Open brackets must be closed in the correct order.
# Every close bracket has a corresponding open bracket of the same type.
 

# Example 1:

# Input: s = "()"

# Output: true

# Example 2:

# Input: s = "()[]{}"

# Output: true

# Example 3:

# Input: s = "(]"

# Output: false

# Example 4:

# Input: s = "([])"

# Output: true

# Example 5:

# Input: s = "([)]"

# Output: false

 

# Constraints:

# 1 <= s.length <= 104
# s consists of parentheses only '()[]{}'.

s=input("enter the parenthesis string: ")
round_bracket_open=0
round_bracket_close=0
curly_bracket_open=0
curly_bracket_close=0
square_bracket_open=0
square_bracket_close=0
for i in s:
    if i=='(':
        round_bracket_open+=1
    elif i==')':
        round_bracket_close+=1
    elif i=='{':
        curly_bracket_open+=1
    elif i=='}':
        curly_bracket_close+=1
    elif i=='[':
        square_bracket_open+=1
    elif i==']':
        square_bracket_close+=1
if round_bracket_close==round_bracket_open and curly_bracket_close==curly_bracket_open and square_bracket_close==square_bracket_open:
    print("true")
else:
    print("false")
