class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        dp = {}
        total = sum(stones)
        target = (total + 1) // 2

        def dfs(i, cur):
            if i == len(stones) or cur >= target:
                return abs(cur - (total - cur))
            
            if (i, cur) in dp:
                return dp[(i, cur)]
            
            dp[(i, cur)] = min(dfs(i+1, cur), dfs(i+1, cur + stones[i]))
            return dp[(i, cur)]
        return dfs(0, 0)