class Solution:
    def hammingWeight(self, n: int) -> int:
        string=bin(n)
        count=0
        print(string)
        for i in string:
            if i=='1':
                count+=1
        return count
