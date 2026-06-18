class Solution:
    def myPow(self, x: float, n: int) -> float:
        result=1
        ogn=n
        if n<0:
            n*=-1
        while n>0:
            if n%2==0:
                x*=x
                n//=2
            else:
                result*=x
                n-=1
        if ogn>0:
            return result
        else:
            return 1/result
