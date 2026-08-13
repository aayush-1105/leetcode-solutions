class Solution:
    def romanToInt(self, s: str) -> int:
        sol=0
        i=0
        while i<len(s):
            print(sol)
            if i==len(s)-1:
                if s[i]=='M':
                    sol+=1000
                elif s[i]=='D':
                    sol+=500
                elif s[i]=='C':
                    sol+=100
                elif s[i]=='L':
                    sol+=50
                elif s[i]=='X':
                    sol+=10
                elif s[i]=='V':
                    sol+=5
                elif s[i]=='I':
                    sol+=1
                break
                
            elif s[i]=='D' and s[i+1]=='M':
                sol+=500
                i+=2
            elif s[i]=='C' and s[i+1]=='M':
                i+=2
                sol+=900
            elif s[i]=='C' and s[i+1]=='D':
                i+=2
                sol+=400
            elif s[i]=='L' and s[i+1]=='M':
                i+=2
                sol+=950
            elif s[i]=='L' and s[i+1]=='D':
                i+=2
                sol+=450
            elif s[i]=='L' and s[i+1]=='C':
                i+=2
                sol+=50
            elif s[i]=='X' and s[i+1]=='M':
                i+=2
                sol+=990
            elif s[i]=='X' and s[i+1]=='D':
                i+=2
                sol+=490
            elif s[i]=='X' and s[i+1]=='C':
                i+=2
                sol+=90
            elif s[i]=='X' and s[i+1]=='L':
                i+=2
                sol+=40
            elif s[i]=='V' and s[i+1]=='M':
                i+=2
                sol+=995
            elif s[i]=='V' and s[i+1]=='D':
                i+=2
                sol+=495
            elif s[i]=='V' and s[i+1]=='C':
                i+=2
                sol+=95
            elif s[i]=='V' and s[i+1]=='L':
                i+=2
                sol+=45
            elif s[i]=='I' and s[i+1]=='M':
                i+=2
                sol+=999
            elif s[i]=='I' and s[i+1]=='D':
                i+=2
                sol+=499
            elif s[i]=='I' and s[i+1]=='C':
                i+=2
                sol+=99
            elif s[i]=='I' and s[i+1]=='L':
                i+=2
                sol+=49
            elif s[i]=='I' and s[i+1]=='X':
                i+=2
                sol+=9
            elif s[i]=='I' and s[i+1]=='V':
                i+=2
                sol+=4
            elif s[i]=='M':
                sol+=1000
                i+=1
            elif s[i]=='D':
                sol+=500
                i+=1
            elif s[i]=='C':
                sol+=100
                i+=1
            elif s[i]=='L':
                sol+=50
                i+=1
            elif s[i]=='X':
                sol+=10
                i+=1
            elif s[i]=='V':
                sol+=5
                i+=1
            elif s[i]=='I':
                sol+=1
                i+=1
        return(sol)
            
            


        
        
