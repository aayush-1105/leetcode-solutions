class MyStack:
    from collections import deque

    def __init__(self):
        self.q1=deque()
        self.q2=deque()
        

    def push(self, x: int) -> None:
        while self.q2:
            self.q1.append(self.q2.popleft())
        self.q1.append(x)
        

    def pop(self) -> int:
        while self.q2:
            self.q1.append(self.q2.popleft())
        while len(self.q1)>1:
            self.q2.append(self.q1.popleft())
        return self.q1.popleft()

            
        

    def top(self) -> int:
        while len(self.q2)>0:
            print(self.q2)
            self.q1.append(self.q2.popleft())
        while len(self.q1)>1:
            self.q2.append(self.q1.popleft())
        temp=self.q1.popleft()
        self.q2.append(temp)
        return temp
        

    def empty(self) -> bool:
        print((self.q1,self.q2))
        while len(self.q2)>0:
            self.q1.append(self.q2.popleft())
        if len(self.q1)==0:
            return True
        return False
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()
