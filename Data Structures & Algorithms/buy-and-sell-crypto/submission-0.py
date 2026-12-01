class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        current = prices[0]
        
        for i in range(0, len(prices)):
            num = prices[i]
            if(num < current): current = num
            else: max_profit =  max(prices[i]-current, max_profit)
        
        return max_profit
        