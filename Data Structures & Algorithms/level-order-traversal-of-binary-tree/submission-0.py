from collections import deque 
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root: return []
        stack, result = deque(), []
        stack.append(root)

        while(stack):
            values = []
            new_lv_stack = deque()

            while(stack):
                node = stack.popleft()
                values.append(node.val)

                if node.left: new_lv_stack.append(node.left)
                if node.right: new_lv_stack.append(node.right)
            
            result.append(values)
            stack = new_lv_stack
        
        return result

