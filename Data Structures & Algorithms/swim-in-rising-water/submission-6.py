class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        dp = {}
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        heap = [(grid[0][0], 0, 0)]
        seen = set()
        while heap:
            cur, r, c = heapq.heappop(heap)
            if (r, c) in seen:
                continue

            seen.add((r, c))
            if r == ROWS - 1 and c == COLS - 1:
                return cur
            
            for dr, dc in dirs:
                nr = dr + r
                nc = dc + c
                if 0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in seen:
                    heapq.heappush(heap, (max(cur, grid[nr][nc]), nr, nc))
        return -1
        