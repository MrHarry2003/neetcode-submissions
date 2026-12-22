# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        stack, current_node = [], root
        last_val = -float('inf')

        # Iterative Inorder Traversal - Gives values of BST in incresing order.
        while current_node or stack:
            while current_node:
                stack.append(current_node)
                current_node = current_node.left
            
            current_node = stack.pop()
            # Values should be in increasing order or else return False.
            if last_val >= current_node.val: return False
            # Update last value encountered.
            last_val = current_node.val
            current_node = current_node.right
        
        return True
        