class Solution:
    def reverseBits(self, n: int) -> int:
        num=str(bin(n)[2::])
        string=''
        for i in range(32-len(num)):
            string+='0'
        string+=num
        string=string[::-1]
        num=int(string,2)
        return num
