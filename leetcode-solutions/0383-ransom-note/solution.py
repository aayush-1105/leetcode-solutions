class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        d1=dict()
        d2=dict()
        for i in magazine:
            if i in d2:
                d2[i]+=1
            else:
                d2[i]=1
        for i in ransomNote:
            if i in d1:
                d1[i]+=1
            else:
                d1[i]=1
        for i in d1:
            if i not in d2:
                return False
            elif d2[i]<d1[i]:
                return False
        return True
