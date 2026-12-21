# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        return self.__dfs_gn_path(root, root.val)
    
    def __dfs_gn_path(self, root: TreeNode, max_value: int, gn_count=0):
        if not root: return gn_count
        # Check if the path's max-value is lesser than current node
        # If true, then push it as good node
        if root.val >= max_value: gn_count += 1
        max_value = max(max_value, root.val)
        # Recursive dfs
        gn_count = self.__dfs_gn_path(root.left, max_value, gn_count)
        gn_count = self.__dfs_gn_path(root.right, max_value, gn_count)
        return gn_count
        