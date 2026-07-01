# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if head:
            if head.next==None:
                return None
            else:
                cur=head
                prev=head
                count1=0
                while cur:
                    cur=cur.next
                    count1+=1
                cur=head
                count1=count1-n
                count2=0
                while cur:
                    
                    if count2!=count1:
                        prev=cur
                        cur=cur.next
                        count2+=1
                    else:
                        if count2==0:
                            head=cur.next
                            cur.next=None
                            return head
                        prev.next=cur.next
                        cur.next=None
                        return head
                        
            return head
        
                
        
