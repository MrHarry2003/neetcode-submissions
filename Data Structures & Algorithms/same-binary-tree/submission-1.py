# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q: return True

        st1, st2 = [p], [q]

        while(st1 and st2):
            node1, node2 = st1.pop(), st2.pop()

            if node1 and node2 and node1.val == node2.val:
                if node1.right or node2.right: 
                    st1.append(node1.right)
                    st2.append(node2.right)
                if node1.left or node2.left: 
                    st1.append(node1.left)
                    st2.append(node2.left)
            else: 
                return False
        
        return not st1 and not st2