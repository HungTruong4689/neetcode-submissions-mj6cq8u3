class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
        res = 0
        l = 0
        product =1
        if k <=1:
            return 0

        for r in range(len(nums)):
            product *= nums[r]
            while product>=k:
                product //=nums[l]
                l+=1
            res += r-l +1
        print(l,r,product,res)

            
        return res
