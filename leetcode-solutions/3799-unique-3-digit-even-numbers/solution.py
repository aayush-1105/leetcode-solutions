class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        l=set()
        for i in range (len(digits)):
            for j in range (len(digits)):
                for k in range (len(digits)):
                    if i==j or j==k or k==i or digits[i]==0:pass
                    else:

                        temp=digits[i]*100+digits[j]*10+digits[k]
                        if temp%2==0:l.add(temp)
        print(l)
        return len(l)


        
