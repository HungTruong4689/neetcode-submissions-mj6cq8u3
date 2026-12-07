class Solution:
    def minFlips(self, s: str) -> int:
        even =0
        odd = 0
        res = 0
        mid = len(s)//2
        for i in range(len(s)):
            if s[i] =='0':
                even+=1
            else:
                odd +=1
        if even == len(s):
            return even//2
        elif odd == len(s):
            return odd//2
        else:
            return min(abs(mid -odd),abs(mid-even))
