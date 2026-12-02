class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        sol=[]
        for i in nums:
            sol.append(i*i)
        sol.sort()
        return sol
