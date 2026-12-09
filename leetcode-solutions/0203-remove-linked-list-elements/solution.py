# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        if head is None: return None
        cur=head
        prev=cur
        while cur:
            if cur.val==val:
                head=cur.next
                cur.next=None
                cur=head
            elif cur.next:
                if cur.next.val==val:
                    cur.next=cur.next.next
                else:
                    cur=cur.next
            else:
                break
        return head
        
