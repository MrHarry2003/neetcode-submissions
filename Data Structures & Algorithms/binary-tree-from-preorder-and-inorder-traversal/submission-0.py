# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # | Inorder: Left->Root->Right | Preorder: Root->Left->Right |
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_idx_map = {val: idx for idx, val in enumerate(inorder)}
        root = self.__build_tree_recursive(0, len(preorder)-1, inorder_idx_map, preorder, 0)[0]
        return root
    
    def __build_tree_recursive(self, start: int, end: int, inorder_map: dict, preorder: List[int], preorder_idx: int) -> (Optional[TreeNode], int):
        if start > end: return None, preorder_idx
        root_val = preorder[preorder_idx]
        root = TreeNode(root_val)
        inorder_idx = inorder_map[root_val]
        preorder_idx += 1

        root.left, preorder_idx = self.__build_tree_recursive(start, inorder_idx-1, inorder_map, preorder, preorder_idx)
        root.right, preorder_idx = self.__build_tree_recursive(inorder_idx+1, end, inorder_map, preorder, preorder_idx)

        return root, preorder_idx