class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        res = 100000
        l =0
        cur_sum = 0
        for r in range(len(nums)):
            cur_sum += nums[r]
            while cur_sum>=target:
                res = min(res,r-l+1)
                cur_sum -= nums[l]
                l+=1
        return res if res <100000 else 0