class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        nums.sort()
        l = 0
        h=0
        lo= mV=100000000000
        for r in range(len(nums)):
            if r-l+1>k:
                l+=1
            if r -l +1 ==k:
                mV = min(mV,nums[r]-nums[l])

        return mV