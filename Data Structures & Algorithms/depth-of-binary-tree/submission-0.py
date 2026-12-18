# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        return self.post_order_height(root, 0)

    def post_order_height(self, root: Optional[TreeNode], height: int):
        if not root: return height

        height += 1
        h1 = self.post_order_height(root.left, height)
        h2 = self.post_order_height(root.right, height)
        return max(h1,h2)