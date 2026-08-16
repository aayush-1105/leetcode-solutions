class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d1=dict()
        d2=dict()

        for i in range (len(s)):
            if s[i] not in d1:
                d1[s[i]]=1
            else:
                d1[s[i]]+=1
        for i in range (len(t)):
            if t[i] not in d2:
                d2[t[i]]=1
            else:
                d2[t[i]]+=1
        if len(d1)<len(d2):
            temp=d1
            d1=d2
            d2=temp
        print(d1,d2)
        for key,value in d1.items():
            print(key,value)
            if key not in d2.keys():
                return False
            if d2[key]!=value:
                return False
        return True

        
