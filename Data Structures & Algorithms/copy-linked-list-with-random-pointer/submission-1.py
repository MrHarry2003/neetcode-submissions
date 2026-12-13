"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head: return None
        node_map = defaultdict(Node)
        new_head = Node(head.val)
        node_map[id(head)] = new_head
        current_node = head.next
        prev_copy = new_head

        while(current_node):
            copy_node = Node(current_node.val)
            prev_copy.next = copy_node
            node_map[id(current_node)] = copy_node
            current_node = current_node.next
            prev_copy = copy_node
        
        current_copy = new_head
        current_node = head
        while(current_node):
            if current_node.random: 
                alternate_copy = node_map[id(current_node.random)]
                current_copy.random = alternate_copy

            current_node = current_node.next
            current_copy = current_copy.next
        
        return new_head