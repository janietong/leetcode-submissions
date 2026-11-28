class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        if not trips:
            return True
        trips.sort(key=lambda x: x[1])

        heap = [] # (end, amount)
        passengers = 0
        for amount, start, end in trips:
            while heap and heap[0][0] <= start:
                passengers -= heapq.heappop(heap)[1]
            heapq.heappush(heap, (end, amount))
            passengers += amount
            if passengers > capacity:
                return False
        return True
