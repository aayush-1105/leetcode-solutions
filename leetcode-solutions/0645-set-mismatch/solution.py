class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        output=[0,len(nums)]
        nums.sort()
        for i in range (0,len(nums)):
            if i!=len(nums)-1 and nums[i]==nums[i+1]:
                output[0]=nums[i]
            if nums[0]!=1:
                output[1]=1
            else:
                if i!=len(nums)-1 and nums[i]+1!=nums[i+1] and nums[i]!=nums[i+1]:
                    output[1]=nums[i]+1  
        return output
        
