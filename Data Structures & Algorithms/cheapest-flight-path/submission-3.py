class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph = defaultdict(list)

        for u, v, t in flights:
            graph[u].append((v, t))
        
        heap = [(0, src, 0)]
        seen = {}
        while heap:
            cost, node, stops = heapq.heappop(heap)
            if stops > k+1:
                continue
            if node in seen and seen[node] <= stops:
                continue
            seen[node] = stops
            if node == dst:
                return cost
            
            for nei, c in graph[node]:
                heapq.heappush(heap, (cost + c, nei, stops + 1))
        return -1

        
        