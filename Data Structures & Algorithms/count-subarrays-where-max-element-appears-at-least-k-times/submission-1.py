class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        res =0
        m = max(nums)
        cnt =0
        l = 0
        for r in range(len(nums)):
            if nums[r] == m:
                cnt +=1
            while cnt == k:
                if nums[l] == m:
                    cnt-=1
                l+=1
            res += l
        return res
