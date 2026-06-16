class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        freq = [0] * len(nums)
        for i in range(0,len(nums)):
            freq[nums[i]]+=1
        r=freq.index(max(freq))
        return r
