class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        nums.sort()
        res = 0
        l = 0
        cum = 0
        for r in range(len(nums)):
            cum += nums[r]
            while nums[r]*(r-l+1)>cum+k:
                cum -= nums[l]
                l+=1 

            res = max(res,r-l+1)
        return res