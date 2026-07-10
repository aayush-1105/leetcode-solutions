class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if s=='':return 0
        maxm=1
        count=1
        d=dict()
        i=0
        j=1
        while i<j and j<len(s):
            if s[i]!=s[j] and s[j] not in d:
                d[s[j]]=1
                count+=1
                j+=1
                maxm=max(maxm,count)
                if s[i] not in d:
                    d[s[i]]=1
                    
            else:
                while s[i]!=s[j]:
                    del d[s[i]]
                    i+=1
                    count=count-1
                maxm=max(maxm,count)
                i+=1
                j+=1
        return maxm




