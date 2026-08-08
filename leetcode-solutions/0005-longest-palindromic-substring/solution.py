class Solution:
    def longestPalindrome(self, s: str) -> str:
        sol=s[0]
        count=0
        for i in range(len(s)):
            l,r=i-1,i+1
            temp=''
            temp_count=0
            while l>=0 and r<len(s) and s[l]==s[r]:

                temp=s[l:r+1]
                if len(temp)>len(sol):
                    sol=s[l:r+1]
                l-=1
                r+=1
            l,r=i,i+1
            temp=''
            temp_count=0

            while l>=0 and r<len(s) and s[l]==s[r]:

                temp=s[l:r+1]
                if len(temp)>len(sol):
                    sol=s[l:r+1]
                l-=1
                r+=1

        return sol




        
