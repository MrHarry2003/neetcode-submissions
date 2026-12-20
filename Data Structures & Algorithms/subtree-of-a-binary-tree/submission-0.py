# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:  
    # Find the node which is equivalent to the root of subroot tree and then
    # run algorithm to detect two same trees from that node of the bigger tree. 
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root and not subRoot: return True
        if not subRoot or not root: return False

        possible_roots = []
        self.__find_same_val_root(root, subRoot.val, possible_roots)

        for possible_root in possible_roots:
            if(self.__is_identical_tree(possible_root, subRoot)):
                return True

        return False
    
    def __find_same_val_root(self, root: Optional[TreeNode], value: int, acc: List[TreeNode]):
        if not root: return
        if root.val == value: acc.append(root)

        self.__find_same_val_root(root.left, value, acc)
        self.__find_same_val_root(root.right, value, acc)
    
    def __is_identical_tree(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        st1, st2 = [root1], [root2]

        while(st1 and st2):
            ele1, ele2 = st1.pop(), st2.pop()

            if ele1 and ele2 and ele1.val == ele2.val:
                if ele1.left or ele2.left:
                    st1.append(ele1.left)
                    st2.append(ele2.left)
                if ele1.right or ele2.right:
                    st1.append(ele1.right)
                    st2.append(ele2.right)
            else:
                return False

        return True
        # return not st1 and not st2