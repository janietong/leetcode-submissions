class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph = defaultdict(list)
        for s, d, p in flights:
            graph[s].append((d, p))
        
        heap = [(0, 0, src)]
        seen = {}

        while heap:
            cost, n, node = heapq.heappop(heap)
            if node == dst:
                return cost
            if n > k:
                continue
            if node in seen and seen[node] <= n:
                continue
            seen[node] = n
            for nei, p in graph[node]:
                heapq.heappush(heap, (cost + p, n + 1, nei))
        return -1