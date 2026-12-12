# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        sz = 0
        tmp = head
        while (tmp != None):
            sz += 1
            tmp = tmp.next
        if sz == n:
            return head.next
        tmp = head
        cnt = 0
        while (tmp != None):
            cnt += 1
            if cnt == sz - n:
                tmp.next = tmp.next.next
                break
            tmp = tmp.next
        return head
