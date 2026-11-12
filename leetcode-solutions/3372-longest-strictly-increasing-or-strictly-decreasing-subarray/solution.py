class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        if len(nums)==1:
            return 1
        sol=0
        count=1
        for i in range (len(nums)):
            if i<len(nums)-1:
                if nums[i]<nums[i+1]:
                    count+=1
                    sol=max(sol,count)
                elif nums[i]==nums[i+1]:
                    sol=max(sol,count)
                    count=1
                else:
                    count=1
                print(count)
        nums=nums[::-1]
        for i in range (len(nums)):
            if i<len(nums)-1:
                if nums[i]<nums[i+1]:
                    count+=1
                    sol=max(sol,count)
                elif nums[i]==nums[i+1]:
                    sol=max(sol,count)
                    count=1
                else:
                    count=1
                print(count)
        return sol

