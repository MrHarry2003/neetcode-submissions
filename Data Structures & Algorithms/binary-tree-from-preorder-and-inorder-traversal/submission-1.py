# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # | Inorder: Left->Root->Right | Preorder: Root->Left->Right |
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # Inorder element index map to quickly access index of elements in inorder
        inorder_idx_map = {val: idx for idx, val in enumerate(inorder)}
        root = self.__build_tree_recursive(0, 
                    len(preorder)-1, 
                    inorder_idx_map, 
                    preorder,
                    0)[0]
        return root
    
    # Divide and recursively build Tree
    def __build_tree_recursive(self, start: int, end: int, inorder_map: dict, preorder: List[int], preorder_idx: int) -> (Optional[TreeNode], int):
        # Given side of Tree falls on restricted area
        if start > end: return None, preorder_idx

        # Get the root value
        root_val = preorder[preorder_idx]
        root = TreeNode(root_val)
        inorder_idx = inorder_map[root_val]
        preorder_idx += 1

        # The elements present before index of root in inorder lies on the left side
        root.left, preorder_idx = self.__build_tree_recursive(start, inorder_idx-1, inorder_map, preorder, preorder_idx)
         # The elements present after index of root in inorder lies on the right side
        root.right, preorder_idx = self.__build_tree_recursive(inorder_idx+1, end, inorder_map, preorder, preorder_idx)

        # Recursively return TreeNode and update the preorder_idx
        return root, preorder_idx