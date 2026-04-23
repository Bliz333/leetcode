"""LeetCode 121: Best Time to Buy and Sell Stock.

https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
"""


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        best_buy = prices[0]
        best_profit = 0

        for price in prices[1:]:
            best_profit = max(best_profit, price - best_buy)
            best_buy = min(best_buy, price)

        return best_profit
