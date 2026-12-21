# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        gn_list = []
        self.__dfs_gn_path(root, root.val, gn_list)
        return len(gn_list)
    
    def __dfs_gn_path(self, root: TreeNode, max_value: int, gn_list: list[TreeNode]):
        if not root: return None
        # Check if the path's max-value is lesser than current node
        # If true, then push it as good node
        if root.val >= max_value: gn_list.append(root)
        max_value = max(max_value, root.val)
        # Recursive dfs
        self.__dfs_gn_path(root.left, max_value, gn_list)
        self.__dfs_gn_path(root.right, max_value, gn_list)
        