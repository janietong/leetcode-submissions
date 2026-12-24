class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        seen = set()
        n = len(points)
        edges = 0
        res = 0
        dist = [float('inf')] * n
        node = 0

        while edges < n - 1:
            nextNode = -1
            seen.add(node)
            for i in range(n):
                if i not in seen:
                    curDist = abs(points[i][0] - points[node][0]) + abs(points[i][1] - points[node][1])
                    dist[i] = min(dist[i], curDist)

                    if nextNode == -1 or dist[i] < dist[nextNode]:
                        nextNode = i
            edges += 1
            node = nextNode
            res += dist[node]
        return res