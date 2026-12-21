class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        ROWS = len(heights)
        COLS = len(heights[0])
        seen = set()
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        heap = [(0, 0, 0)]

        while heap:
            cur, r, c = heapq.heappop(heap)
            if r == ROWS - 1 and c == COLS - 1:
                return cur
            
            if (r, c) in seen:
                continue
            
            seen.add((r, c))

            for dr, dc in dirs:
                nr = dr + r
                nc = dc + c
                if 0 <= nr < ROWS and 0 <= nc < COLS:
                    heapq.heappush(heap, (max(cur, abs(heights[nr][nc] - heights[r][c])), nr, nc))
        
        return -1