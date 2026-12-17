class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cost = prices[0]
        sell = prices[0]
        result = 0
        for x in prices:
            if x <= cost or x < sell:
                result += sell - cost
                cost = x
            sell = x
        result += sell - cost
        return result

