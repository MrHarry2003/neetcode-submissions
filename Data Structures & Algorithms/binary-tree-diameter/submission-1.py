# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode], height=0) -> int:
        if not root: return 0
        diameter = 0

        def dfs(node):
            nonlocal diameter
            if not node:
                return 0
            l, r = dfs(node.left), dfs(node.right)
            diameter = max(diameter, l + r)     # path through this node, in edges
            return 1 + max(l, r)        # height given to the parent
        
        dfs(root)
        return diameter