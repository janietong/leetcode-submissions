class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {}

        def dfs(i, holding):
            if i >= len(prices):
                return 0

            if (i, holding) in dp:
                return dp[(i, holding)]

            if holding:
                res = max(prices[i] + dfs(i+2, False), dfs(i+1, True))
            else:
                res = max(-prices[i] + dfs(i+1, True), dfs(i+1, False))

            dp[(i, holding)] = res
            return res
        return dfs(0, False)