class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        sol=[]
        temp=[]
        n=len(nums)
        def back():
            if len(temp)>=n:
                sol.append(temp.copy())
                return
            for x in nums:
                if x not in temp:
                    temp.append(x)
                    back()
                    temp.pop()
        back()
        return sol
