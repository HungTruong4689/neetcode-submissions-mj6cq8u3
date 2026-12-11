class Solution:
    def resultsArray(self, nums: List[int], k: int) -> List[int]:
        l = 0
        res = []
        for r in range(len(nums)):
            if r -l +1 >k:
                l+=1
            if r -l +1 ==k:
                if nums[r]-nums[l]==k-1:
                    res.append(nums[r])
                else:
                    res.append(-1)
            
        return res
