# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        list_len = 0
        current_node = head
        while(current_node):
            list_len += 1
            current_node = current_node.next
        
        element_from_last = list_len//2
        st_node, st_node_prev = head, None
        # Find the boundary elements for the other half elements of linkedlist
        for i in range(list_len - element_from_last):
            if(i == list_len - element_from_last -1): 
                st_node_prev = st_node
            st_node = st_node.next
        
        # No need to perform any action
        if(list_len < 3): return

        prev_node, current_node = st_node, st_node.next
        prev_node.next = None
        # Reverse the elements in the other half
        for i in range(element_from_last-1):
            next_node = current_node.next
            current_node.next = prev_node
            prev_node = current_node
            current_node = next_node
        
        st_node_prev.next = None # Split into two linkedlist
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