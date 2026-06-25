class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        di=dict()
        nums=list(set(nums))
        nums.sort()
        count=1
        longest=0
        l=0
        r=l+1
        d=1
        di[0]=1
        while l<len(nums)-1 and r<len(nums):
            
            if nums[l]+d==nums[r]:
                if l not in di.keys():
                    di[l]=2
                    r+=1
                    d+=1
                else:
                    di[l]+=1
                    r+=1
                    d+=1

            else:
                l+=1
                r=l+1
                d=1
        return max(di.values())

