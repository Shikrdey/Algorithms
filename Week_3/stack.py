# 3. Stack -> Last in, first out (LIFO)

class Stack:
    def __init__(self):
        self.stack = []

    def isempty(self):
        return self.stack == []

    def push(self, v):
        self.stack.append(v)

    def pop(self):
        v = None 
        if not self.isempty():
            v = self.stack.pop()
        return v

    def __str__(self):
        return str(self.stack)

if __name__=="__main__":
    
    st = Stack()
    st.push(10)
    st.push(20)
    st.push(30)

    print(st.isempty()) # False
    print(st) # [10, 20, 30]
    print(st.pop()) # 30
    print(st.pop()) # 20
    print(st.pop()) # 10
    print(st.pop()) # None
    print(st.isempty()) # True
        