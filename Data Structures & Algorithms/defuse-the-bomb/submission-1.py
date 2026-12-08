class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        n = len(code)
        res = [0] * n
        if k == 0:
            return res
            
        temp = code * 2
        
        if k > 0:
            # Window for index 0 is indices 1 to k
            start, end = 1, k
        else:
            # Window for index 0 (at index n in temp) is n+k to n-1
            start, end = n + k, n - 1
            
        S = sum(temp[start : end + 1])
        
        for i in range(n):
            res[i] = S
            S -= temp[start]
            S += temp[end + 1]
            start += 1
            end += 1
            
        return res
