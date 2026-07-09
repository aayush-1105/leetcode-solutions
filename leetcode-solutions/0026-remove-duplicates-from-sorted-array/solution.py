class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        i=0
        j=1
        while i<j and j<len(nums):
            if nums[i]==nums[j]:
                j+=1
            else:
                i+=1
                nums[i]=nums[j]
                j+=1
        k=i+1
        return k
