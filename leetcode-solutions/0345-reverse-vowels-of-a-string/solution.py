class Solution:
    def reverseVowels(self, s: str) -> str:
        l=[]
        for i in range(len(s)):
            if s[i] in 'aeiouAEIOU':
                l.append([s[i],i])

        l=l[::-1]

        j=0
        sol=''
        for i in s:
            if i not in 'aeiouAEIOU':
                sol+=i
            else:

                sol+=l[j][0]
                j+=1
        

        return sol
