class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        for i in range(0,len(nums)):
            temp=str(nums[i])
            val=0
            for j in temp:
                val+=int(j)
                print(i,j)
            if i==val:
                return i
        return -1

        
