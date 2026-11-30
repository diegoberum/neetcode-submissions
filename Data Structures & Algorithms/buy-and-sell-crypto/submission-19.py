class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        # buy low and sell high
        buy, sell = 0, 1
        profit = 0

        while buy < sell and sell < len(prices):
            
            if prices[buy] > prices[sell]:
                buy = sell
            
            profit = max(profit, prices[sell] - prices[buy])
            # always inc sell pointer
            sell += 1
        
        return profit

        