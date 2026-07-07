class Solution:
    def sumAndMultiply(self, n: int) -> int:
        if n==0:
            return 0
        x=''
        n=str(n)
        L=[]
        L1=[]
        for i in n:
            if i!='0':
                L.append(i)
        for i in L:
            x=x+i
        x=int(x)
        for i in L:
            L1.append(int(i))
        return (x*sum(L1))
        
