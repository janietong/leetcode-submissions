class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        dp = {}
        ROWS = len(obstacleGrid)
        COLS = len(obstacleGrid[0])

        def dfs(r, c):
            if r < 0 or r == ROWS or c < 0 or c == COLS or obstacleGrid[r][c] == 1:
                return 0
            
            if (r, c) in dp:
                return dp[(r, c)]
            
            if r == ROWS - 1 and c == COLS - 1:
                return 1

            count = dfs(r+1, c) + dfs(r, c+1)
            dp[(r, c)] = count
            return count
        return dfs(0, 0)
