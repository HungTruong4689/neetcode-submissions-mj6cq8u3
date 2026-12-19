class Solution:
    def makeGood(self, s: str) -> str:
        stack = []
        for i in s:
            print(i)
            print(stack and stack[-1].lower() == i.lower())
            if stack and stack[-1].lower() == i.lower():
                stack.pop()
            else:
                stack.append(i)
        return "".join(stack)
