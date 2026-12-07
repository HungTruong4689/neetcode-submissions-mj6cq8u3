class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        arr = {'a', 'e', 'i', 'o', 'u'}
        res = 0
        cnt=0
        l=0
        for r in range(len(s)):
            if s[r] in arr:
                cnt +=1
            if r -l +1>k:
                if s[l] in arr:
                    cnt -=1
                l+=1
            res = max(res,cnt)
        return res
