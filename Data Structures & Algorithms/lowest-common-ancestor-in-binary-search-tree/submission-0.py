# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        return self.__dfs_lca(root, p.val, q.val)
    
    # This solution assumes that both p and q node exists in the BST
    def __dfs_lca(self, root: TreeNode, p_node_val: int, q_node_val: int):
        if not root or root.val == p_node_val or root.val == q_node_val:
            return root
        
        left = self.__dfs_lca(root.left, p_node_val, q_node_val)
        right = self.__dfs_lca(root.right, p_node_val, q_node_val)

        if left and right: return root
        return left if left else right
        