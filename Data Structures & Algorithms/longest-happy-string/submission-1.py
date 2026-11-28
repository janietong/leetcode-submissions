class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        res = []
        heap = [(-a, "a"), (-b, "b"), (-c, "c")]
        heapq.heapify(heap)

        while heap:
            count, char = heapq.heappop(heap)
            if count >= 0:
                continue
            if len(res) > 1 and res[-1] == res[-2] == char:
                if not heap:
                    break
                count2, char2 = heapq.heappop(heap)
                if count2 >= 0:
                    break
                res.append(char2)
                count2 += 1
                heapq.heappush(heap, (count2, char2))
                heapq.heappush(heap, (count, char))
            else:
                res.append(char)
                count += 1
                heapq.heappush(heap, (count, char))
        return "".join(res)