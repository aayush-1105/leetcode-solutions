# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        cur=head
        if head==None:
            return head
        if cur.next==None:
            return head
        n=cur.next
        cur.next=None
        p=cur
        cur=n
        while cur:
            n=cur.next
            cur.next=p
            p=cur
            cur=n
        return p
        
