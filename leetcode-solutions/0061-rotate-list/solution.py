# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if head is None: return None
        end=head
        cur=head
        count=0
        cur=head
        while cur:
            cur=cur.next
            count+=1
        cur=head
        while cur:
            if cur.next:
                cur=cur.next
            else:
                break
        cur.next=head
        x=k%count
        for i in range (count-x-1):
            end=end.next
        head=end.next
        end.next=None
        return head

        
