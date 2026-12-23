class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        d=dict()
        for i in range(len(s)):
            if s[i] in d:
                if d[s[i]]!=t[i]:
                    return False
            else:
                d[s[i]]=t[i]
        print(d)
        for i in range(len(s)):
            if t[i]!=d[s[i]]:
                return False
        if len(d.values())!=len(list(set(d.values()))):
            return False
        return True
