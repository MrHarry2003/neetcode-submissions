# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if(head == None): return None

        curr_value = head.val
        prev_node = None
        node = None
        while(True):
            node = ListNode(curr_value, prev_node)
            head = head.next
            if(head is None): break
            curr_value = head.val
            prev_node = node
        
        return node