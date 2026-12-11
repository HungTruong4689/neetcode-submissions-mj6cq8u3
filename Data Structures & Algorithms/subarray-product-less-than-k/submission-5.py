class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
        res = 0
        l = 0
        product =1

        for r in range(len(nums)):
            product *= nums[r]
            print(r,product)
            if product <k:
                res += r -l +1
                print(res)
            else:
                product /= nums[l]
                l+=1
                if product <k:
                    res += r -l +1
        print(l,r,product,res)

            
        return res
