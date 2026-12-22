class Solution:
    def search(self, nums: list[int], target: int) -> int:
        if len(nums)==1:
            if nums[0]==target:
                return 0
            else:
                return -1
        start=0
        end=len(nums)-1
        mid=(end-start)//2 
        while start<=end:
            print(start,mid,end)
            if nums[mid]==target:
                return mid
            elif nums[mid]>target:
                end=mid-1
                mid=(end-start)//2
            else:
                start=mid+1
                mid=((end-start)//2)+start
        return -1
