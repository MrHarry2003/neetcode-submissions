# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head or not head.next: return None

        start = end = head
        for i in range(n-1):
            end = end.next
        
        prev = None
        while(end and end.next):
            prev = start
            start = start.next
            end = end.next
        
        if prev: prev.next = start.next
        else: head = start.next
        start.next = None

        return head

        