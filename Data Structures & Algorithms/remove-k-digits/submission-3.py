import sys

# Increase the limit to handle 100,000+ digits (or set to 0 for unlimited)
sys.set_int_max_str_digits(100000) 
class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []
        for c in num:
            while k >0 and stack and stack[-1]>c:
                k-=1
                stack.pop()
            stack.append(c)
        stack = stack[:len(stack)-k]
        res = "".join(stack)
        return str(int(res)) if res else "0"