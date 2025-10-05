class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x==0:
            return True
        else:
            s=str(x)
            s_rev=s[::-1]
            if s==s_rev:
                return True
            else :
                return False

        
