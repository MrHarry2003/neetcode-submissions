from collections import deque
"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node: return None
        
        val_node_map, dq = {}, deque()
        head_node = Node(node.val)
        val_node_map[node.val] = head_node
        # processed set will help not to process duplicate nodes
        dq, processed = deque(), set()
        dq.append(node); processed.add(node.val)

        while(dq):
            curr_node = dq.popleft()
            new_node = val_node_map[curr_node.val] # Will always have new node here

            for neighbor in curr_node.neighbors:
                n_val = neighbor.val
                n_node = val_node_map[n_val] if n_val in val_node_map else Node(n_val)
                new_node.neighbors.append(n_node)
                val_node_map[n_val] = n_node # New node mapped for its reuse

                if n_val not in processed:
                    dq.append(neighbor)
                    processed.add(n_val)
                
        return head_node