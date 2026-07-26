class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if nums[0]==target:return 0
        if len(nums)==2:
            if nums[0]==target:
                return 0
            elif nums[1]==target:
                return 1
            else:
                return -1
        start=0
        end=len(nums)-1
        mid=end//2
        while start<end:
            mid=(end+start)//2
            if end-start==1:
                if nums[start]==target:return start
                elif nums[end]==target:return end
                elif nums[mid]==target:return mid
                else:return -1
                

            print(start,mid,end)
            if nums[start]==target:return start
            elif nums[end]==target:return end
            elif nums[mid]==target:return mid

            if nums[start]<nums[mid]:
                if target<nums[mid] and target>nums[start]:
                    end=mid-1
                elif target<nums[mid] and target<nums[start]:
                    start=mid+1
                elif target>nums[mid]:
                    start=mid+1
            elif nums[start]>nums[mid]:
                if target>nums[mid] and target<nums[end]:
                    start=mid+1
                elif target>nums[mid] and target>nums[end]:
                    end=mid-1
                elif target<nums[mid]:
                    end=mid-1
        return -1

        
