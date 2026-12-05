class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0
        for i in range(len(prices)):
            diff = 0
            for j in range(i+1, len(prices)):
                if (prices[j] - prices[i]) > diff:
                    diff = prices[j] - prices[i]
            if diff > best:
                best = diff

        return best