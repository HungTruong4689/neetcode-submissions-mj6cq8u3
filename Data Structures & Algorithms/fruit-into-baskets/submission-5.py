class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        res = 0
        l = 0
        s = [-1, -1]
        for r in range(len(fruits)):
            if fruits[r] not in s:
                # 1. Keep the previous fruit (fruits[r-1]) and add the new one
                keep = fruits[r - 1] if r > 0 else -1
                old = s[1] if s[0] == keep else s[0]
                s = [keep, fruits[r]]
                
                # 2. Shrink from the left until the dropped fruit is completely gone
                # (Find the last occurrence of `old` before `r` and move `l` past it)
                if old != -1:
                    l = r - 1
                    while l > 0 and fruits[l - 1] == keep:
                        l -= 1

            res = max(res, r - l + 1)
        return res