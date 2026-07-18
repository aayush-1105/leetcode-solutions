class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res=[]
        temp=[]
        n=len(nums)
        def backtrack(i):
            if i==n:
                res.append(temp[:])
                return
            #dont include
            backtrack(i+1)
            #include
            temp.append(nums[i])
            backtrack(i+1)
            temp.pop()
        backtrack(0)
        return res
        
