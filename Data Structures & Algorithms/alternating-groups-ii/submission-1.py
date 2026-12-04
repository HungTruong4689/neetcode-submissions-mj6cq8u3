class Solution:
    def numberOfAlternatingGroups(self, colors: List[int], k: int) -> int:
        res = 0
        ath_len =1
        n = len(colors)
        for i in range(1,n+k-1):
            if colors[i%n] != colors[(i-1) %n]:
                ath_len +=1
            else:
                ath_len =1
            if ath_len >=k:
                res +=1
        

        return res
