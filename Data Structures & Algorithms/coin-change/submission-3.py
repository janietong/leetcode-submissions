class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = {}

        def dfs(i, want):
            if (i, want) in dp:
                return dp[(i, want)]
            
            if want == 0:
                return 0

            if i >= len(coins) or want < 0:
                return float('inf')
            
            count = 0
            take = 1 + dfs(i, want - coins[i])
            leave = dfs(i+1, want)
            
            count = min(take, leave)
            dp[(i, want)] = count
            return count
        res = dfs(0, amount)
        return res if res != float('inf') else -1
