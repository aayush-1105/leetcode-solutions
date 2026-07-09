"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head is None: return None
        cur=head
        sol=Node(cur.val)
        curs=sol
        cur=cur.next
        D=dict()
        while cur:
            curs.next=Node(cur.val)
            curs=curs.next
            cur=cur.next
        curs=sol
        cur=head
        while curs:
            D[cur]=curs
            curs=curs.next
            cur=cur.next
        curs=sol
        cur=head
        while cur:
            if cur.random:
                curs.random=D[cur.random]
            
            cur=cur.next
            curs=curs.next
        return sol
        
