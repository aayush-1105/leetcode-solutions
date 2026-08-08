class Solution:
    def reverseWords(self, s: str) -> str:
        L=s.split()[::-1]
        return " ".join(L)

        
