class Solution:
    def reverseDegree(self, s: str) -> int:
        sol=0
        x='abcdefghijklmnopqrstuvwxyz'
        d=dict()
        for i in range(0,len(x)):
            d[x[i]]=26-i
        print(sol)
        for i in range(0,len(s)):
            sol+=d[s[i]]*(i+1)
            print("Reversed index:",d[s[i]],"Index in string:",i+1)
            print(sol)
        return sol
