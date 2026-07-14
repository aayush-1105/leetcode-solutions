class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        def power(n):
            if n<1:
                return False
            elif n==1:
                return True
            elif n>1 and n%4==0:
                return power(n/4)
            else:
                return False
        return power(n)
        
