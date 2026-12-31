class MinStack:

    def __init__(self):
        self.s=[]
        self.k=math.inf

    def push(self, value: int) -> None:
        if not self.s:
            self.s.append(value); self.k=value
        elif value<self.k:
            self.s.append(2*value-self.k)
            self.k= value
        else:
            self.s.append(value)

    def pop(self) -> None:
        y=self.s.pop()
        if y<self.k:
            self.k = 2 * self.k - y
            
    def top(self) -> int:
        if self.s[-1] < self.k:
            return self.k
        else:
            return self.s[-1]

    def getMin(self) -> int:
        return self.k
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()