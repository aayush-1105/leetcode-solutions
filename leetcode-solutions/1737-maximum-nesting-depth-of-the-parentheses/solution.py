class Solution:
    def maxDepth(self, s: str) -> int:
        count=0
        i=0
        while i<len(s):
            if s[i]=='(':
                temp=0
                while i<len(s):
                    if s[i]=='(':
                        temp+=1
                        count=max(count,temp)
                    elif s[i]==')':
                        temp-=1
                    i+=1
                
            else:
                i+=1
        return count
            
