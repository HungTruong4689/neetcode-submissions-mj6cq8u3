class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        res = 0
        l = 0
        s = 0
        for r in range(len(arr)):
            s+= arr[r]
            if r-l+1>k:
                s-= arr[l]
                l+=1
            print(s, s/k)
            if r-l +1==k:
                res+= 1 if s/k >= threshold else 0
            
        return res