# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        cur1=list1
        cur2=list2
        head=None
        tail=None

        while cur1 or cur2:
            if head==None:
                if cur1:
                    if cur2:
                        if cur1.val<cur2.val:
                            head=cur1
                            tail=cur1
                            cur1=cur1.next
                        else:
                            head=cur2
                            tail=cur2
                            cur2=cur2.next
                    else:
                        head=cur1
                        tail=cur1
                        cur1=cur1.next
                else:
                    head=cur2
                    tail=cur2
                    cur2=cur2.next

                
            else:
                if cur1:
                    if cur2:
                        if cur1.val<cur2.val:
                            tail.next=cur1
                            tail=tail.next
                            cur1=cur1.next
                        else:
                            tail.next=cur2
                            tail=tail.next
                            cur2=cur2.next
                    else:
                        tail.next=cur1
                        tail=tail.next
                        cur1=cur1.next
                else:
                    tail.next=cur2
                    tail=tail.next
                    cur2=cur2.next



                    

                
                
        return head

        
        
