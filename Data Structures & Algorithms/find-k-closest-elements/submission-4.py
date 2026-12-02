class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l = 0
        q = deque([])

        for r in range(len(arr)):
            q.append(arr[r])
            while len(q) > k:
                if abs(q[0] - x) <= abs(q[-1] - x):
                    q.pop()
                else:
                    q.popleft()
        return list(q)
