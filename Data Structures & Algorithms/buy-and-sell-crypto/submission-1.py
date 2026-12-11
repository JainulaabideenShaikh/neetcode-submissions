class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        lowest = prices[0]
        res = 0
        for n in range (1, len(prices)):
            if lowest>prices[n]:
                lowest = prices[n]
            else:
                cal = prices[n]-lowest
                if res<cal:
                    res = cal
        return res
            