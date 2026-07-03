# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        cur1=headA
        cur2=headB
        count1=0
        count2=0
        while cur1:
            cur1=cur1.next
            count1+=1
        while cur2:
            cur2=cur2.next
            count2+=1
        if count1<count2:
            cur1=headB
            cur2=headA
        else:
            cur1=headA
            cur2=headB
        countmax=max(count1,count2)
        countmin=min(count1,count2)
        for i in range (0,(countmax-countmin)):
            if cur1.next:
                cur1=cur1.next
            else:
                break   
        p=cur2
        while cur1:
            if cur1 and cur2 and cur1==cur2:
                    return cur2
            else:
                cur2=cur2.next
                cur1=cur1.next
    '''    while cur1:
            while cur2:
                if cur1 and cur2 and cur1==cur2:
                    return cur2
                else:
                    cur2=cur2.next
            if cur1.next:
                cur1=cur1.next
                cur2=p
            else:
                break'''
                

