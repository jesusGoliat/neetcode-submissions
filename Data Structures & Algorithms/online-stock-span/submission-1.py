class StockSpanner:

    def __init__(self):
        self.stack = []
    def next(self, price: int) -> int:
        count = 1
        while self.stack and self.stack[-1][1] <= price:
            day,_ = self.stack.pop()
            count += day
        self.stack.append((count,price))
        return self.stack[-1][0]

        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)