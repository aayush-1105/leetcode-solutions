class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest=prices[0]
        max_profit=0
        for i in range (0,len(prices)):
            if lowest>prices[i]:
                lowest=prices[i]
            max_profit=max(max_profit,prices[i]-lowest)
        return max_profit
                


