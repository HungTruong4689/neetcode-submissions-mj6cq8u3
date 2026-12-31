class Solution:
    def maxWidthRamp(self, nums: List[int]) -> int:
        res = 0
        l = 0
        for r in range(len(nums)):
            if nums[l]> nums[r]:
                l+=1
            else:
                res = max(res,r-l)
        return res