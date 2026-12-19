class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        d=dict()
        sol=[]
        for i in range(1,len(nums)+1):
            d[i]=0
        for i in nums:
            d[i]=1
        for key,value in d.items():
            if value==0:
                sol.append(key) 
        return sol
