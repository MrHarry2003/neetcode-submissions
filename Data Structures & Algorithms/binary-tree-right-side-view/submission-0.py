from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root: return []
        queue, result = deque(), []
        queue.append(root)

        while(queue):
            current_len = len(queue)

            while(current_len):
                node = queue.popleft()
                if current_len == 1: result.append(node.val)
                if node.left: queue.append(node.left)
                if node.right: queue.append(node.right)
                current_len -= 1
            
        return result