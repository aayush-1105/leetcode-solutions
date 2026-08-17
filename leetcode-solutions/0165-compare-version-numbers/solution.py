class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        l1=version1.split('.')
        l2=version2.split('.')
        temp=[]
        for i in l1:
            temp.append(int(i))
        l1=temp.copy()
        temp=[]
        for i in l2:
            temp.append(int(i))
        l2=temp.copy()
        while l1 and l1[-1]==0:
            l1.pop()
        while l2 and l2[-1]==0:
            l2.pop()
            
        print(l1,l2)
        if l1<l2:
            return -1
        elif l1==l2:
            return 0
        return 1
