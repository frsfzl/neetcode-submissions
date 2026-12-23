class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        minimum = 100
        right = 0
        while right < len(prices):
            minimum = min(prices[right], minimum)
            profit = max(prices[right] - minimum, profit)
            right += 1
        return profit