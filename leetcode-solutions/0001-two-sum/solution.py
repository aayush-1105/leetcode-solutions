class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d=dict()
        sol=[]
        for i in range (0,len(nums)):
            if target-nums[i] in d.keys():
                sol=[i,d[target-nums[i]]]
                sol.sort()
            else:
                d[nums[i]]=i
        return sol


