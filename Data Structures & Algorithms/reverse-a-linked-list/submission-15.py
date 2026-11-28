# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        
        arr = []

        cur = head
        while cur:
            arr.append(cur.val)
            cur = cur.next
        
        arr.reverse()

        cur = head
        for a in arr:
            cur.val = a
            cur = cur.next
        return head