class Solution:
    def addDigits(self, num: int) -> int:
        string=str(num)
        sol='00'
        while len(sol)!=1:
            print("before",string,sol)
            sol=0
            for i in string:
                sol+=int(i)
            sol=str(sol)
            string=str(sol)
            print("after",string,sol)
        
        sol=int(sol)
        return sol

        
