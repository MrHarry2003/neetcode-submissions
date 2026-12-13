# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry_int = 0
        current_node_l1, current_node_l2 = l1, l2
        new_head, prev_sum_node = None, None

        while(current_node_l1 or current_node_l2):
            num1 = num2 = 0
            if current_node_l1:
                num1 = current_node_l1.val
                current_node_l1 = current_node_l1.next
            if current_node_l2:
                num2 = current_node_l2.val
                current_node_l2 = current_node_l2.next

            node_sum = num1 + num2 + carry_int
            carry_int = node_sum//10
            if(node_sum > 9): node_sum = node_sum%10

            sum_node = ListNode(node_sum)
            if not new_head: new_head = sum_node
            else: prev_sum_node.next = sum_node
            prev_sum_node = sum_node

        if carry_int:
            sum_node = ListNode(carry_int)
            prev_sum_node.next = sum_node
        
        return new_head