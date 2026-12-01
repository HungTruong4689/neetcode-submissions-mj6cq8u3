class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mV = 1000000000000
        mP = 0
        for i in range(len(prices)):
            mV = min(mV,prices[i])
            mP = max(mP, prices[i] - mV)


        return mP