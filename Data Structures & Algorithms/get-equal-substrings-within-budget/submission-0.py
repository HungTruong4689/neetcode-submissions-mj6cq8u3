class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        res = 0
        cur_sum = 0
        l = 0
        for r in range(len(s)):
            cur_sum += abs(ord(t[r]) - ord(s[r]))
            while cur_sum>maxCost:
                cur_sum -= abs(ord(t[l]) - ord(s[l]))
                l+=1
            res = max(res,r-l+1)
        return res