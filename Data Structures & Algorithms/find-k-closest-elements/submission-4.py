class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        diff = 100000
        l = 0
        res = []
        for r in range(len(arr)):
            if r -l +1 >k:
                l+=1
            if r -l +1 ==k:
                if abs(arr[r]-x)<=diff:
                    diff = abs(arr[r]-x)
                    res = arr[l:r+1]
        return res