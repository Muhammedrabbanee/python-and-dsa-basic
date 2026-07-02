#Valid Parantheses

def isValid(s):
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}

    for ch in s:
        if ch in "({[":
            stack.append(ch)
        else:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()

    return len(stack) == 0
s = "()[]{}"
print("Input:", s)
print("Output:", isValid(s))

#implement Queue using Stack

class MyQueue:

    def __init__(self):
        self.stack1 = []
        self.stack2 = []

    def push(self, x):
        self.stack1.append(x)

    def pop(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        return self.stack2.pop()

    def peek(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        return self.stack2[-1]

    def empty(self):
        return len(self.stack1) == 0 and len(self.stack2) == 0

q = MyQueue()

q.push(10)
q.push(20)
q.push(30)

print("Front Element:", q.peek())
print("Removed:", q.pop())
print("Front Element:", q.peek())
print("Is Queue Empty?", q.empty())

# Daily Temperature

def dailyTemperatures(temperatures):
    result = [0] * len(temperatures)
    stack = []

    for i in range(len(temperatures)):
        while stack and temperatures[i] > temperatures[stack[-1]]:
            index = stack.pop()
            result[index] = i - index

        stack.append(i)

    return result
temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
print("Temperatures:", temperatures)
print("Answer:", dailyTemperatures(temperatures))