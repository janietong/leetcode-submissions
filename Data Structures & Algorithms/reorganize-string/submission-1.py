class Solution:
    def reorganizeString(self, s: str) -> str:
        count = Counter(s)
        heap = [(-val, char) for char, val in count.items()]
        heapq.heapify(heap)

        res = ""
        while heap:
            negVal, char = heapq.heappop(heap)
            if negVal >= 0:
                break
            if res and res[-1] == char:
                if not heap:
                    break
                negVal2, char2 = heapq.heappop(heap)
                if negVal2 >= 0:
                    break
                res += char2
                negVal2 += 1
                heapq.heappush(heap, (negVal2, char2))
                heapq.heappush(heap, (negVal, char))
            else:
                res += char
                negVal += 1
                heapq.heappush(heap, (negVal, char))

        return res if len(res) == len(s) else ""