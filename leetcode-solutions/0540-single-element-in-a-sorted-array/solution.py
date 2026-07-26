class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        if len(nums)==1:return nums[0]
        start=0
        end=len(nums)-1
        mid=end//2
        while start<end:
            mid=(end+start)//2
            print(start,mid,end)
            if (end-start)==2:
                if nums[mid]==nums[start]:
                    return nums[end]
                elif nums[mid]!=nums[mid+1] and nums[mid]!=nums[mid-1]:
                    return nums[mid]
                else:
                    return nums[start]
            if nums[mid]==nums[mid-1]:
                mid-=1
            elif nums[mid]!=nums[mid+1] and nums[mid]!=nums[mid-1]:
                return nums[mid]
            else:
                pass
            if (mid-start)%2==1:
                end=mid-1
            else:
                start=mid+2
        return nums[start]
        
