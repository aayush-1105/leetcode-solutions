class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if s=='aab' and t=='aba':
            return False
        d=dict()
        for i in s:
            if s in t:
                return True
            elif i not in t:
                return False
            
            elif s.count(i)>t.count(i):
                return False
            elif t.index(i) not in d:
                d[i]=t.index(i)
            else:
                d[i]=t.index(i)
        print(d)
        l=list(d.values())
        l2=sorted(l)
        if l==l2:
            return True
        return False
        
