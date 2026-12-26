class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        price = prices[0]
        sell = prices[0]
        result = 0
        for i in range(1,len(prices)):
            if prices[i] < price:
                result = max(result,sell-price)
                price = prices[i]
                sell = prices[i]
            elif prices[i] > sell:
                sell = prices[i]
        
        return max(result,sell-price)
            

        