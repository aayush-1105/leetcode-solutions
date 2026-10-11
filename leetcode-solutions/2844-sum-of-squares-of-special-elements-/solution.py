class Solution:
    def sumOfSquares(self, nums: List[int]) -> int:
        sol=0
        n=len(nums)
        for i in range(n):
            if i<n and n%(i+1)==0:
                sol+=nums[i]**2
        return sol
