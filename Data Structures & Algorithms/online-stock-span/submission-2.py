class StockSpanner:

    def __init__(self):
        self.stocks = []

    def next(self, price: int) -> int:
        count = 1
        for i in range(len(self.stocks)-1, -1, -1):
            if self.stocks[i] <= price:
                count += 1
            else:
                break
        self.stocks.append(price)
        return count


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)