class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        if 1 not in nums:return 0
        maxm=0
        i=0
        j=1
        while i<j and j<len(nums):
            if nums[i]==1 and nums[j]==1:
                maxm=max(maxm,j-i)
                j+=1
            else:
                i=j
                j+=1
        return maxm+1
