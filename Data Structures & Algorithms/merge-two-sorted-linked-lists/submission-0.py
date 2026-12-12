# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if(list2 is None and list1 is None): return None

        head = None
        if(list2 is None or (list1 is not None and list2.val >= list1.val)):
            head = ListNode(list1.val)
            list1 = list1.next
        elif(list1 is None or (list2 is not None  and list1.val > list2.val)):
            head = ListNode(list2.val)
            list2 = list2.next
        
        current_node = head
        while(list1 is not None and list2 is not None):
            ele_l1 = list1.val
            ele_l2 = list2.val
            selected = ele_l2

            if(ele_l1 >= ele_l2):
                list2 = list2.next
            else:
                selected = ele_l1
                list1 = list1.next
            
            node = ListNode(selected)
            current_node.next = node
            current_node = node
        
        if(list1 is not None): 
            self.__append_rest_nodes(list1, current_node)

        if(list2 is not None): 
            self.__append_rest_nodes(list2, current_node)
        
        return head
    
    def __append_rest_nodes(self, rest_node, current_node):
        while(rest_node is not None):
            node = ListNode(rest_node.val)
            current_node.next = node
            current_node = node
            rest_node = rest_node.next