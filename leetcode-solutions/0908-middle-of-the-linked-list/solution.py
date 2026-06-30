# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        cur=head
        if head==None:
            return head
        if cur.next==None:
            return head
        count=0
        while cur:
            count+=1
            cur=cur.next
        if count%2==0:
            mid=(count+2)//2
        else:
            mid=(count+1)//2

        
        print(mid)
        cur=head
        count=0
        while cur:
            count+=1
            if count==mid:
                return cur
            cur=cur.next

