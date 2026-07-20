class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        sol=[]
        temp=[]
        nums.sort()
        n=len(nums)
        d=dict()
        def sub(i):
            if i>=n:
                sol.append(temp.copy())
                return
            sub(i+1)
            temp.append(nums[i])
            sub(i+1)
            temp.pop()
        sub(0)
        for i in sol:
            if tuple(i) not in d.keys():
                d[tuple(i)]=1
        ans=[]
        for i in d.keys():
            ans.append(list(i))
        return ans

        
