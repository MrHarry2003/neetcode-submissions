# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next or not head.next.next:
            return

        # Find the midpoint using slow/fast pointers
        slow, fast = head, head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        # Split the linked list
        st_node = slow.next
        slow.next = None

        # Reverse the second half
        prev_node = None
        current_node = st_node
        # Reverse the elements in the other half
        while(current_node):
            next_node = current_node.next
            current_node.next = prev_node
            prev_node = current_node
            current_node = next_node
        
        current_node = head # head of linkedlist of starting elements
        st_node = prev_node # head of linkedlist of reversed elements from the last
        while(st_node):
            next_node_c = current_node.next
            next_node_s = st_node.next
            # Rearrange into places
            current_node.next = st_node
            st_node.next = next_node_c
            current_node = next_node_c
            st_node = next_node_s