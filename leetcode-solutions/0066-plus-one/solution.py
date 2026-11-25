class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        if digits[-1]!=9:
            digits[-1]+=1
            return digits
        temp=[1]
        while digits and digits[-1]==9:
            temp.append(0)
            digits.pop()
        if digits==[]:
            return temp
            
        digits[-1]+=1
        temp.pop(0)
        digits=digits+temp
        print(digits)
        return digits
        
