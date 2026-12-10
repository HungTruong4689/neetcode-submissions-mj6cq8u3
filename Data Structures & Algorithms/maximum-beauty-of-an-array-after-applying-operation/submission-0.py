class Solution:
    def maximumBeauty(self, nums: List[int], k: int) -> int:
        l = 0
        cur_sum = 0
        res = 0
        for r in range(len(nums)):
            cur_sum +=nums[r]
            mid = cur_sum // (r-l+1)
            if mid > nums[l]+k:
                cur_sum -= nums[l]
                l+=1
                continue
            res = max(res,r-l+1)
        return res