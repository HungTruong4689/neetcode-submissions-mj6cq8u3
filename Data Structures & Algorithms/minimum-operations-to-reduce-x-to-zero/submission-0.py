class Solution:
    def minOperations(self, nums: List[int], x: int) -> int:
        l,r = 0,len(nums)-1
        res = 0
        while x>0 and l<r:
            if nums[l]>x and nums[r]>x:
                break
            if nums[l]<=nums[r] and nums[l]<=x:
                res+=1
                x -= nums[l]
                l+=1
            if nums[r]<nums[l] and nums[r]<=x:
                res+=1
                x -= nums[r]
                r-=1
        if l ==r and nums[l]<=x:
            res+=1
        return res if res >0 else -1
