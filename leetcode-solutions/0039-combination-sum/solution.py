class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        sol=[]
        temp=[]
        n=len(candidates)
        sumn=0
        def back(i):
            nonlocal sumn
            if i>=n:
                if sumn==target:
                    sol.append(temp.copy())
                return
            if sumn>target:
                return
            if sumn==target:
                sol.append(temp.copy())
                return
            back(i+1)
            temp.append(candidates[i])
            sumn+=candidates[i]
            back(i)
            sumn-=candidates[i]
            temp.pop()
        back(0)
        return sol


            
                
