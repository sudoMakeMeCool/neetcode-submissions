class MinStack:

    def __init__(self):
        self.stack = []
        self.minStac = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.stack) == 1:
            self.minStac.append(val)
        else:
            self.minStac.append(min(self.minStac[-1], val))

    def pop(self) -> None:
        self.stack.pop()
        self.minStac.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStac[-1]
