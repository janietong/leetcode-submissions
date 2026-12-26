class Solution:
    def buildMatrix(self, k: int, rowConditions: List[List[int]], colConditions: List[List[int]]) -> List[List[int]]:
        rowGraph = defaultdict(list)
        colGraph = defaultdict(list)

        for a, b in rowConditions:
            rowGraph[a].append(b)
        
        for l, r in colConditions:
            colGraph[l].append(r)
        
        def helper(graph, res):
            visiting = set()
            visited = set()

            def isCycle(node):
                if node in visiting:
                    return True
                if node in visited:
                    return False
                
                visiting.add(node)
                for nei in graph[node]:
                    if isCycle(nei):
                        return True
                
                res.append(node)
                visiting.remove(node)
                visited.add(node)
                return False
            for i in range(1, k+1):
                if isCycle(i):
                    return []
            return res[::-1]

        rows = helper(rowGraph, [])
        cols = helper(colGraph, [])

        if not cols or not rows:
            return []

        colMap = {num: i for i, num in enumerate(cols)}
        matrix = [[0] * k for _ in range(k)]
        for r, num in enumerate(rows):
            matrix[r][colMap[num]] = num
        return matrix