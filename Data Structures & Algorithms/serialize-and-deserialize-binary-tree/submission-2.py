# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root: return ''
        dq, tree_str = deque(), ''
        dq.append(root)

        # Breadth First Search(BFS) serialization
        while(dq):
            node = dq.popleft()
            tree_str += f'{node.val if node else 'N'},'

            if node:
                dq.append(node.left)
                dq.append(node.right)

        return tree_str[:len(tree_str)-1] # Strip the last ','
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data: return None
        tree_nodes = data.split(',')
        root_node, dq = TreeNode(int(tree_nodes[0])), deque()
        dq.append(root_node)
        current_position = 0

        # If we analyze how we serialize the tree node, we will see that
        # our serailized string will always be in size of 3, 5, 7, 9, etc.
        while(current_position+2 < len(tree_nodes)):
            node = dq.popleft()
            left_node = tree_nodes[current_position+1]
            right_node = tree_nodes[current_position+2]

            # For Left Node
            if left_node == 'N': 
                node.left = None
            else:
                node.left = TreeNode(int(left_node))
                dq.append(node.left)
            # For Right Node
            if right_node == 'N': 
                node.right = None
            else:
                node.right = TreeNode(int(right_node))
                dq.append(node.right)
            # Increment by 2
            current_position += 2

        return root_node
