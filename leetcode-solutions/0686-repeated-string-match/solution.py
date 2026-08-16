class Solution:
    def repeatedStringMatch(self, a: str, b: str) -> int:
        og=a
        count=1
        i=(len(b)//len(a))+2
        for x in range (i):
            if b in a:
                return count
            else:
                a+=og
                count+=1
        return -1

        
