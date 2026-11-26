class Solution:
    def canAliceWin(self, n: int) -> bool:
        n-=10
        if n<0:
            return False
        n-=9
        if n<0:
            return True
        n-=8
        if n<0:
            return False
        n-=7
        if n<0:
            return True
        n-=6
        if n<0:
            return False
        n-=5
        if n<0:
            return True
        n-=4
        if n<0:
            return False
        n-=3
        if n<0:
            return True
        n-=2
        if n<0:
            return False
        n-=1
        if n<0:
            return True
        return True
        
        
