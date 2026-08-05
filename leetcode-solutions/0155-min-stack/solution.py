class MinStack:

    def __init__(self):
        self.stack=[]
        self.minn=[]
        #print(self.minn)

    def push(self, value: int) -> None:
        self.stack.append(value)
        if self.minn==[]:
            self.minn.append(value)
        else:
            if self.minn[-1]>=value:
                self.minn.append(value)
        #print(self.minn)
    def pop(self) -> None:
        #print("Stack:",self.stack)
        #print("minn:",self.minn)
        temp=self.stack.pop()
        if temp==self.minn[-1]:
            self.minn.pop()
        #print(self.minn)
    def top(self) -> int:
        #print(self.minn)
        return self.stack[-1]

    def getMin(self) -> int:
        ##print(self.minn)
        return self.minn[-1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
