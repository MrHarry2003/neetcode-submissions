class DoublyLinkedlist:
    def __init__(self, val: int, key: int, prev = None, next = None):
        self.val = val
        self.map_key = key
        self.prev = prev
        self.next = next
    
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.current_capacity = 0

        # key to node map
        self.cache = {} 

        # Doubly LinkedList pointers
        self.head = None
        self.tail = None

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.__move_to_recently_used(node)
            return node.val
        return -1

    def put(self, key: int, value: int) -> None:
        node = None
        if key in self.cache:
            node = self.cache[key]
            node.val = value
        else:
            if self.current_capacity == self.capacity:
                self.__remove_least_recently_used_node()
                
            node = DoublyLinkedlist(value, key)
            self.cache[key] = node
            self.current_capacity += 1
        
        if self.head is None: 
            self.head = node
            self.tail = node
        else:
            self.__move_to_recently_used(node)
    
    def __move_to_recently_used(self, node):
        if node == self.tail: return # no need to do anything
        if node == self.head: self.head = node.next
        if node.next: node.next.prev = node.prev
        if node.prev: node.prev.next = node.next
        node.next = None
        self.tail.next = node
        node.prev = self.tail
        self.tail = node
    
    def __remove_least_recently_used_node(self):
        if self.head is None: return
        node_to_remove = self.head

        if self.head.next:
            self.head = self.head.next
            self.head.prev = None
        
        if node_to_remove.map_key in self.cache:
            del self.cache[node_to_remove.map_key]

        node_to_remove.next = None
        self.current_capacity -= 1

