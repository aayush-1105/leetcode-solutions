class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        for i in range (len(nums)):
            print (i)
            if nums[i]>target:
                return i
            elif nums[i]==target:
                return i
            elif nums[i]<target and i==len(nums)-1:
                return i+1
            elif nums[i]<target and nums[i+1]>target:
                return i+1
            
