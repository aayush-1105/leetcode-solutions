class StockSpanner:

    def __init__(self):
        self.stack=[]
        self.count=0
        self.temp=0
        

    def next(self, price: int) -> int:
        if self.stack ==[]:
            self.stack.append([price,1])
            return 1
        self.count=1
        while self.stack!=[] and price>=self.stack[-1][0]:
            self.temp=self.stack.pop()[1]
            self.count+=self.temp
        self.stack.append([price,self.count])
        
        return self.count

# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)
