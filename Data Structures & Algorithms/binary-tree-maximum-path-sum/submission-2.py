# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # A variant of diameter(find diameter of a tree) problem
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        max_sum = -float('inf')

        # Depth first search
        def dfs(root: Optional[TreeNode]) -> int:
            nonlocal max_sum
            if not root: return 0

            left_sum, right_sum = dfs(root.left), dfs(root.right)
            max_sum = max(max_sum, root.val+left_sum+right_sum)

            max_path = max(left_sum, right_sum)
            # If a negative encountered is bigger than the path's sum then break the path
            if root.val < 0 and abs(root.val) > max_path: return 0
            return root.val+max_path
        
        dfs(root)
        return max_sum
            