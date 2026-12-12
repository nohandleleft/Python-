# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        n = 0
        tmp = head
        while tmp != None:
            n += 1
            tmp = tmp.next
        if n <= 1:
            return head
        res = head.next
        lst = None
        tmp = head
        while tmp != None:
            nxt = None
            if tmp.next != None:
                nxt = tmp.next.next
                tmp.next.next = tmp
                if lst != None:
                    lst.next = tmp.next
            else:
                if lst != None:
                    lst.next = tmp
            lst = tmp
            tmp = nxt
        lst.next = None
        return res
