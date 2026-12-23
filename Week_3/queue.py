# 4. Queue -> First in, first out (FIFO)

class Queue:
    
    def __init__(self):
        self.queue = []

    def isempty(self):
        return self.queue == []

    def enqueue(self, v):
        self.queue.append(v)

    def dequeue(self):
        v = None
        if not self.isempty():
            v = self.queue[0]
            self.queue = self.queue[1:]
        return v

    def __str__(self):
        return str(self.queue)

if __name__=="__main__":

    qe = Queue()
    qe.enqueue(10)
    qe.enqueue(20)
    qe.enqueue(30)

    print(qe.isempty()) # False
    print(qe.dequeue()) # 10
    print(qe.dequeue()) # 20
    print(qe.dequeue()) # 30
    print(qe.dequeue()) # None

    print(qe.isempty()) # True