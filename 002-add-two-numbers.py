# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        head = None
        tail = None
        lst = 0
        while l1 or l2:
            a = 0
            b = 0
            if l1:
                a = l1.val
            if l2:
                b = l2.val
            if head is None:
                head = ListNode((a + b + lst) % 10)
                tail = head
            else:
                tail.next = ListNode((a + b + lst) % 10)
                tail = tail.next
            lst = (a + b + lst) // 10
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        if lst:
            tail.next = ListNode(lst)
            tail = tail.next
        return head
        
