class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        new=[]
        parity=1
        for i in nums:
            if i<0:
                new.append(-i)
            else:
                new.append(i)
        new.sort()
        x=new[-1]
        y=new[-2]
        if x not in nums:
            parity*=-1
        if y not in nums:
            parity*=-1
        sol=x*y*10**5
        return sol
