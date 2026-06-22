class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        L=[0,0,0,0,0]
        for i in range (0,len(text)):
            if text[i]=='b':
                L[0]+=1
            elif text[i]=='a':
                L[1]+=1
            elif text[i]=='l':
                L[2]+=1
            elif text[i]=='o':
                L[3]+=1
            elif text[i]=='n':
                L[4]+=1
        print(L)
        L[2]//=2
        L[3]//=2
        return min(L)
