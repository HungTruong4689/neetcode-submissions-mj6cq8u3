import sys

# Increase the limit to handle 100,000+ digits (or set to 0 for unlimited)
sys.set_int_max_str_digits(100000) 

class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        stack = [] # [char,count]

        for c in s:
            if stack and stack[-1][0]== c:
                stack[-1][1]+=1
            else:
                stack.append([c,1])
            if stack[-1][1]==k:
                stack.pop()
        return ''.join(char * count for char,count in stack)
                   
