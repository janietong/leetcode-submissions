class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        ROWS = len(matrix)
        COLS = len(matrix[0])
        dirs = [(0, 1), (1, 0), (-1, 0), (0, -1)]
        dp = {}

        def dfs(r, c):
            if (r, c) in dp:
                return dp[(r, c)]
            
            res = 1
            for dr, dc in dirs:
                nr = dr + r
                nc = dc + c

                if 0 <= nr < ROWS and 0 <= nc < COLS and matrix[nr][nc] > matrix[r][c]:
                    res = max(res, 1 + dfs(nr, nc))
            dp[(r, c)] = res
            return res
        
        res = 0
        for r in range(ROWS):
            for c in range(COLS):
                res = max(res, dfs(r, c))
        return res