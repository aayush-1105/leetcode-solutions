class Solution:
    def findComplement(self, num: int) -> int:
        binary=bin(num)
        binary=binary[2:]
        print(binary)
        sol=''
        for i in binary:
            if i=='0':
                sol+='1'
            else:
                sol+='0'
        print(sol)
        temp=0
        sol=sol[::-1]
        for i in range(len(sol)):
            temp+=int(sol[i])*2**i
        sol=int(temp)
        return sol
