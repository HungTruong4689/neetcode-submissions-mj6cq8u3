class Solution:
    def resultsArray(self, nums: List[int], k: int) -> List[int]:
        l = 0
        res = []
        count = 1
        for r in range(len(nums)):
            if r >0 and nums[r]-nums[r-1]==1:
                count+=1
            else:
                count =1
            if r >= k-1:
                if count >=k:
                    res.append(nums[r])
                else:
                    res.append(-1)
            
        return res
