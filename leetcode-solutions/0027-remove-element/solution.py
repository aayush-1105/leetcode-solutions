class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        i=0
        length=len(nums)
        while i <len(nums):
            print(i)
            if i<length:
                if nums[i]==val:
                    nums.pop(i)
                    length-=1
                else:
                    i+=1
            else:
                return len(nums)

