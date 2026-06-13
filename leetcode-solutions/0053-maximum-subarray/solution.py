class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum=0
        cur_sum=0
        pos=0
        #Single elements
        if len(nums)==1:
            return nums[0]
        
        #All negative elements
        for i in nums:
            if i>0:
                pos=1
            else:
                pass
        if pos==0:
            return max(nums)
        for i in range (0, len(nums)):
            
            cur_sum=max(nums[i],cur_sum+nums[i])
            max_sum=max(max_sum,cur_sum)
        return max_sum

        
