class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        res = 0
        l = 0
        s = [-1,-1]
        for r in range(len(fruits)):
            if fruits[r] not in s:
                s[0] = s[1]
                s[1] = fruits[r]
            print(s)
            while s[0] != -1 and fruits[l]!=s[0]:
                l+=1
            res = max(res,r-l+1)
        return res