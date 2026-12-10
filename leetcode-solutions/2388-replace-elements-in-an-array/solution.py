class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d=dict()
        for i in range(len(nums)):
            d[nums[i]]=i
        for i in operations:
            x=i[0]
            y=i[1]
            index=d[x]
            del d[x]
            d[y]=index
            nums[index]=y
        return nums
