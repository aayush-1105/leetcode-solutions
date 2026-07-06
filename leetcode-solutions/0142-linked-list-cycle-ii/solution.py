# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head==None or head.next==None:
            return None
        slow=head.next
        fast=head.next.next
        while fast:
            if slow==fast:
                slow=head
                while slow!=fast:
                    slow=slow.next
                    fast=fast.next
                return fast
            elif slow!=fast and fast.next!=None:
                if fast.next.next is None:
                    return None
                slow=slow.next
                fast=fast.next.next
            else:
                return None
        return None
        
