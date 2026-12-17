class Solution:
    def firstUniqChar(self, s: str) -> int:
        d=dict()
        d2=dict()
        for i in s:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        
        for i in range (len(s)):
            d2[s[i]]=i
        for key,value in d.items():
            if value==1:
                return d2[key]
        return -1
