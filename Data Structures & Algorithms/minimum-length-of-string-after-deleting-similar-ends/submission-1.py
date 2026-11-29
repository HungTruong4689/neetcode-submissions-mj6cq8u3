class Solution:
    def minimumLength(self, s: str) -> int:
        if len(s)==1:
            return 1
        l,r = 0, len(s)-1
        res = len(s)
        while l<=r and s[l] == s[r]:
            res -=2
            l+=1
            r-=1
        return res
