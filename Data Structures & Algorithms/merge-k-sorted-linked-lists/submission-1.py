# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists: return None

        i, len_of_list = 0, len(lists)
        if len_of_list == 1: return lists[0]

        merged_list = []
        while(i < len_of_list):
            if(i+1 < len_of_list):
                merged_list.append(self.megreTwoLists(lists[i], lists[i+1]))
                i += 2
            else:
                merged_list.append(lists[i])
                i += 1
        
        return self.mergeKLists(merged_list)
    
    def megreTwoLists(self, head1: Optional[ListNode], head2: Optional[ListNode]):
        dummy = ListNode()
        current = dummy

        while(head1 and head2):
            if head1.val <= head2.val:
                current.next = head1
                head1 = head1.next
            elif head2:
                current.next = head2
                head2 = head2.next

            current = current.next
            
        current.next = head1 if head1 else head2
        current = dummy.next
        dummy.next = None
        return current