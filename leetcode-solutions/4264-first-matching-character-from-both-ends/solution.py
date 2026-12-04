class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        for i in range (len(s)):
            t=s[len(s)-i-1]
            if s[i]==t:
                return i
        return -1
