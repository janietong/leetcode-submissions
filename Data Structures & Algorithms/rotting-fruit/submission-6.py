class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        q = deque([])
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r, c))
        
        res = 0
        while q:
            qLen = len(q)
            for _ in range(qLen):
                r, c = q.popleft()
                for dr, dc in dirs:
                    nr = dr + r
                    nc = dc + c
                    if nr < 0 or nr == ROWS or nc < 0 or nc == COLS or grid[nr][nc] == 0:
                        continue
                    if grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        q.append((nr, nc))
            if q:
                res += 1
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    return -1
        return res

