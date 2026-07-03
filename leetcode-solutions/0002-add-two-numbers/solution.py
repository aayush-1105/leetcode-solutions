# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        cur1=l1
        cur2=l2
        count1=0
        count2=0
        head=ListNode(0)
        cur=head
        while cur1:
            cur1=cur1.next
            count1+=1
        while cur2:
            cur2=cur2.next
            count2+=1
        count=max(count1,count2)
        if count2>count1:
            cur1=l2
            cur2=l1
        else:
            cur1=l1
            cur2=l2
        while cur1:
            while cur2:
                sumn=cur1.val+cur2.val+cur.val
                if sumn>9:
                    rem=sumn%10
                    cur.val=rem
                    cur.next=ListNode(int(((sumn-rem)/10)))
                    cur=cur.next
                else:
                    cur.val=sumn
                    cur.next=ListNode(0)
                    cur=cur.next
                cur1=cur1.next
                cur2=cur2.next
            if cur1==None:
                cur=head
                cur=cur.next
                prev=head
                while cur:
                    if cur.next:
                        prev=cur
                        cur=cur.next
                    else:
                        if cur.val==0:
                            prev.next=None
                            return head
                        else:
                            return head
            sum2=cur1.val+cur.val
            if sum2>9:
                cur.val=sum2%10
                cur.next=ListNode(int((sum2/10)))
                cur1=cur1.next
                cur=cur.next
            else:
                cur.val=cur1.val+cur.val
                cur1=cur1.next
                cur.next=ListNode(int((0)))
                cur=cur.next
        if head.next==None:
            return head
        
        cur=head
        cur=cur.next
        prev=head
        while cur:
            if cur.next:
                prev=cur
                cur=cur.next
            else:
                if cur.val==0:
                    prev.next=None
                    return head
                else:
                    return head
                        
        return head



        
