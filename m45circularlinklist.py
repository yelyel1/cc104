class CNode:
    def __init__(self, data):
        self.data = data
        self.next = None
class CircularLinkedList:
    def __init__(self):
        self.head = None
    def insert(self, data):  # O(n)
        new_node = CNode(data)
        if not self.head:
            self.head = new_node