class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        n = len(code)
        if k ==0:
            return [0]*n
        code = code + code
        if k >0:
            return code[k%n:(k%n)+n]
        else:
            return code[(n+k)%n:((n+k)%n)+n]
