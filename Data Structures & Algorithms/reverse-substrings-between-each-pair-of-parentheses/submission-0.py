class Solution:
    def reverseParentheses(self, s: str) -> str:
        stack=[]
        cur =""
        for c in s:
            if c ==")":
                while stack and stack[-1]!= "(":
                    cur += stack.pop()
                stack.pop()
                for i in cur:
                    stack.append(i)
                cur =""
            else:
                stack.append(c)
        print(stack)
        return "".join(stack)