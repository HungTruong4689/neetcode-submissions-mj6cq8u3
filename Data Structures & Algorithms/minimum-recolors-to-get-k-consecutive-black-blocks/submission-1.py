class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        L = 0
        res = 10000000000000
        score =0
        for R in range(len(blocks)):
            if blocks[R]=='W':
                score+=1
            if R -L +1>k:
                if blocks[L] =="W":
                    score-=1
                    L+=1
            if R -L + 1 ==k:
                res = min(res,score)
        return res