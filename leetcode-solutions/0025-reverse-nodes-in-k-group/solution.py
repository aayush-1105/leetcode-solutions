# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if head is None: return None
        cur=head
        temp=[]
        L=[]
        while cur:
            temp.append(cur.val)
            if len(temp)==k:
                temp=temp[::-1]
                L.append(temp)
                temp=[]
            cur=cur.next
        '''temp.sort(reverse=True)'''
        L.append(temp)
        print(L)
        head=None
        for i in range (len(L)):
            for j in L[i]:
                if head is None:
                    head=ListNode(j)
                    cur=head
                else:
                    cur.next=ListNode(j)
                    cur=cur.next
        return head

        
        
