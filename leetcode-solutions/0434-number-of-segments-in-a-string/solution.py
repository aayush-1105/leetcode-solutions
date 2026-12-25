class Solution:
    def countSegments(self, s: str) -> int:
        l=s.split(' ')
        
        
        while '' in l:
            l.remove('')
        print(l)
        return len(l)
