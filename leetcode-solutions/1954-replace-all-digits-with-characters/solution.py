class Solution:
    def replaceDigits(self, s: str) -> str:
        string='abcdefghijklmnopqrstuvwxyz'
        l=[]
        for i in range(len(s)):
            print(s[i])
            if s[i] in string:
                l.append(s[i])
            else:
                temp=string.index(s[i-1])
                l.append(string[temp+int(s[i])])
        sol=''
        sol=''.join(l)
        return sol


        
