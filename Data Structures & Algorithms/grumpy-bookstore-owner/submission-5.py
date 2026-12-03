class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        w1,w2 = 0,0
        res = 0
        for i in range(len(customers)):
            if i < minutes:
                w1+= customers[i]
            if i>=minutes and grumpy[i]==0:
                w2+= customers[i]
        print(w1,w2)
        res = max(res,w1+w2)
        l=0
        for r in range(minutes,len(customers)):
            w1-= customers[l]
            w1+= customers[r]
            if grumpy[r] ==0:
                w2 -= customers[r]
            if grumpy[l] ==0:
                w2 += customers[l]
            l+=1
            print(w1,w2)
            res = max(res,w1+w2)
            print(res)
        return res 
