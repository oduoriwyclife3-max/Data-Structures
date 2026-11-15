#Write a program to perform enqueuer and dequeuer in a Queue [8]
class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)
        print(f"Enqueued: {item}")

    def dequeue(self):
        if not self.items:
            print("Queue Underflow!")
            return None
        item = self.items.pop(0)
        print(f"Dequeued: {item}")
        return item

    def display(self):
        print("Current Queue contents:", self.items)

# ==========================================
# Testing the Queue
# ==========================================
if __name__ == "__main__":

    my_queue = Queue()

    print("=== Test 1: Dequeuing an Empty Queue ===")
    my_queue.dequeue()  

    print("\n=== Test 2: Enqueueing Items ===")
    my_queue.enqueue(10)
    my_queue.enqueue(20)
    my_queue.enqueue(30)
    my_queue.display()  

    print("\n=== Test 3: Dequeuing Items (FIFO Order) ===")
    my_queue.dequeue()   
    my_queue.display()   

    print("\n=== Test 4: Mixed Operations ===")
    my_queue.enqueue(40)
    my_queue.dequeue()   
    my_queue.display()   