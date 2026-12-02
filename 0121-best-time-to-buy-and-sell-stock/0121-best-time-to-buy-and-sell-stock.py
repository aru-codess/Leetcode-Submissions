class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_prof = -1e9
        min_till = 0

        i = 1
        n = len(prices)

        while i < n:
            if prices[i] < prices[min_till]:
                min_till = i
            max_prof = max(max_prof, prices[i] - prices[min_till])
            i += 1
        
        return 0 if max_prof == -1e9 else max_prof

