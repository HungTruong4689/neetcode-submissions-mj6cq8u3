class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        res = 0
        l = 0
        s = set()
        for r in range(len(fruits)):
            s.add(fruits[r])
            while len(s)>2:
                s.remove(fruits[l])
                l+=1
            res = max(res,r-l+1)
        return res