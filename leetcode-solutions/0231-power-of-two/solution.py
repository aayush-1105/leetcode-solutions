class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        def power(n):
            if n==1:
                return True
            elif n<1:
                return False
            elif n>1:
                return power(n/2)
        return power(n)
