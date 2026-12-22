class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for c in asteroids:
            while stack and stack[-1]>=0 and c<0:
                if stack[-1] < abs(c):
                    stack.pop()
                    continue
                elif stack[-1]==abs(c):
                    stack.pop()
                break
            else:
                stack.append(c)
        return stack