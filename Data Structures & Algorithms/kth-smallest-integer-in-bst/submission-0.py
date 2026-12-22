# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack, current_node, counter_tr = [], root, 0

        # Inorder traversal gives values of BST in increasing order.
        while current_node or stack:
            while current_node:
                stack.append(current_node)
                current_node = current_node.left
            
            counter_tr += 1
            current_node = stack.pop()
            # When we reach kth element traversing in inorder.
            if counter_tr == k: return current_node.val
            current_node = current_node.right
        
        return -1