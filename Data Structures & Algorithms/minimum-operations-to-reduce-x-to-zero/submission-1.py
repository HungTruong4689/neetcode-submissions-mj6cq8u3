class Solution:
    def minOperations(self, nums: List[int], x: int) -> int:
        l,r = 0, len(nums)-1
        res =0
        while l<=r:
            if nums[l]<=x:
                x -= nums[l]
                res+=1
                l+=1
            if nums[r]<=x:
                x-= nums[r]
                res+=1
                r-=1
            if x<=0 or (nums[l]>x and nums[r]>x):
                break
        return res if res >0 else -1
