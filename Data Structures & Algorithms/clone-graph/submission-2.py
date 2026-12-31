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
        if not node:
            return None

        val_node_map = {node.val: Node(node.val)}
        dq = deque([node])

        while dq:
            curr_node = dq.popleft()
            new_node = val_node_map[curr_node.val]

            for neighbor in curr_node.neighbors:
                n_val = neighbor.val

                if n_val not in val_node_map:
                    val_node_map[n_val] = Node(n_val)
                    dq.append(neighbor)

                new_node.neighbors.append(val_node_map[n_val])

        return val_node_map[node.val]