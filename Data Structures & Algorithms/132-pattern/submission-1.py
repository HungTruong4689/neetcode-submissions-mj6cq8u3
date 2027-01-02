class Solution:
    def find132pattern(self, nums: List[int]) -> bool:
        stack = []
        curMin = nums[0]
        for c in nums:
            while stack and c>= stack[-1][0]:
                stack.pop()
            if stack and c> stack[-1][1]:
                return True
            curMin = min(curMin,c)
            stack.append([c,curMin])
        return False