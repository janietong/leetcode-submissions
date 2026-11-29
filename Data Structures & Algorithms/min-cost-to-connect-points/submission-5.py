class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        dist = [float('inf')] * n
        node = 0
        res = 0
        seen = set()
        edges = 0

        while edges < n - 1:
            seen.add(node)
            nextNode = -1
            for i in range(n):
                if i not in seen:
                    curCost = abs(points[node][0] - points[i][0]) + abs(points[node][1] - points[i][1])
                    dist[i] = min(dist[i], curCost)
                    if nextNode == -1 or dist[i] < dist[nextNode]:
                        nextNode = i
            node = nextNode
            edges += 1
            res += dist[nextNode]
        return res
