class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph = defaultdict(list)
        for u, v, p in flights:
            graph[u].append((v, p))
        heap = [(0, -1, src)]

        seen = {}
        while heap:
            price, count, node = heapq.heappop(heap)
            if count > k or (node in seen and count > seen[node]):
                continue
            seen[node] = count

            if node == dst:
                return price
            
            for nei, p in graph[node]:
                heapq.heappush(heap, (p + price, count + 1, nei))
        return -1