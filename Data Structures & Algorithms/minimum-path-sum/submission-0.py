class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        dp = {}

        def dfs(r, c):
            if r < 0 or r == ROWS or c < 0 or c == COLS:
                return float('inf')
            
            if (r, c) in dp:
                return dp[(r, c)]
            
            if r == ROWS - 1 and c == COLS - 1:
                return grid[r][c]

            cur = grid[r][c] + min(dfs(r + 1, c), dfs(r, c+1))
            dp[(r, c)] = cur
            return cur
        return dfs(0, 0)