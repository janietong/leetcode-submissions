class FreqStack:

    def __init__(self):
        self.maxCnt = 0
        self.stacks = {}
        self.freq = {}

    def push(self, val: int) -> None:
        valCount = self.freq.get(val, 0) + 1
        self.freq[val] = valCount
        if valCount > self.maxCnt:
            self.maxCnt = valCount
            self.stacks[valCount] = []
        self.stacks[valCount].append(val)

    def pop(self) -> int:
        res = self.stacks[self.maxCnt].pop()
        self.freq[res] -= 1
        if not self.stacks[self.maxCnt]:
            self.maxCnt -= 1
        return res


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()