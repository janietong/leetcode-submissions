class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        dp = {}

        def dfs(l, r):
            if l > r:
                return 0
            
            if (l, r) in dp:
                return dp[(l, r)]
                
            even = (l - r) % 2 == 0
            left = piles[l] if even else 0
            right = piles[r] if even else 0
            dp[(l, r)] = max(left + dfs(l+1, r), right + dfs(l, r-1))
            return dp[(l, r)]
        alice = dfs(0, len(piles) - 1)
        total = sum(piles)
        return alice > total - alice