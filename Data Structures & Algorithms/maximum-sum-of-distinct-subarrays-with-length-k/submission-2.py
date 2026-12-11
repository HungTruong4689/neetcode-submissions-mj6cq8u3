class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        l =0
        s = set()
        cur_sum = 0
        res = 0
        for r in range(len(nums)):
            cur_sum += nums[r]
            while nums[r] in s:
                s.remove(nums[l])
                cur_sum -= nums[l]
                l+=1
            if r -l+1 >k:
                s.remove(nums[l])
                cur_sum -= nums[l]
                l+=1
            if r- l +1 == k:
                res = max(res,cur_sum)
            
            s.add(nums[r])
        return res
