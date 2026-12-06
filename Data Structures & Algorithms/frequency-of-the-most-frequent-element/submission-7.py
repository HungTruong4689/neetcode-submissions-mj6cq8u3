class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        nums.sort()
        res = 0
        l = 0
        for r in range(1,len(nums)):
            while nums[r] - nums[l] >k:
                l+=1
            res = max(res,r-l+1)
        return res