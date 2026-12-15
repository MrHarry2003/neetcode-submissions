# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int, tail_of_last_grp=None) -> Optional[ListNode]:
        if not head or k == 1: return head
        current, kth_head = head, None
        steps = 1

        # Fast pointer is already on 1st node when starting so count that explicitly
        # and if fast pointer has a neighbour then add it explicitly
        while(current):
            if steps == k:
                kth_head = current
                break
            
            current = current.next
            steps += 1
        
        # Less than k elements left
        if(not kth_head):
            if tail_of_last_grp: tail_of_last_grp.next = head
            return head
        
        # Remaining group
        next_group = kth_head.next
        kth_head.next = None
        
        # Reverse the k group and assign the next pointers
        new_head, tail = self.__reverse_node_items(head)
        if tail_of_last_grp: tail_of_last_grp.next = new_head

        # Recursion
        if next_group: 
            self.reverseKGroup(next_group, k, tail)
        
        return new_head
    
    # Helper function
    def __reverse_node_items(self, head: ListNode):
        prev_node = head
        current_node = head.next
        prev_node.next = None
        tail_ele = prev_node

        while(current_node):
            next_node = current_node.next
            current_node.next = prev_node
            prev_node = current_node
            current_node = next_node
        
        return prev_node, tail_ele
    
    # For debugging
    def __print_nodes(self, head: ListNode):
        while(head):
            print(head.val, end=' ')
            head = head.next
        print()