class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        dist = [float('inf')] * n
        edges = 0
        res = 0
        seen = set()
        node = 0

        while edges < n - 1:
            seen.add(node)
            nextNode = -1
            for i in range(n):
                if i not in seen:
                    curDist = abs(points[node][0] - points[i][0]) + abs(points[node][1] - points[i][1])
                    dist[i] = min(dist[i], curDist)
                    if nextNode == -1 or dist[i] < dist[nextNode]:
                        nextNode = i
            node = nextNode
            edges += 1
            res += dist[node]
        return res