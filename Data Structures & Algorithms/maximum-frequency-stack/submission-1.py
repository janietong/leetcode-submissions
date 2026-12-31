class FreqStack:

    def __init__(self):
        self.stackHeap = []
        self.freq = {}
        self.i = 0

    def push(self, val: int) -> None:
        self.freq[val] = self.freq.get(val, 0) + 1
        heapq.heappush(self.stackHeap, (-self.freq[val], -self.i, val))
        self.i += 1

    def pop(self) -> int:
        if self.stackHeap:
            count, idx, val = heapq.heappop(self.stackHeap)
            self.freq[val] -= 1
            return val


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()