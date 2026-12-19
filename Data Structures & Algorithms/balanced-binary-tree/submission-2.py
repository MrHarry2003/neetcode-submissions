# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self.__dfs_height(root)[1] <= 1
    
    def __dfs_height(self, root: Optional[TreeNode], max_diff=0) -> (int, int):
        if not root: return 0, max_diff

        hl, max_diff = self.__dfs_height(root.left, max_diff)
        hr, max_diff = self.__dfs_height(root.right, max_diff)
        max_diff = max(max_diff, abs(hl-hr))

        return 1 + max(hl, hr), max_diff