class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        sol=[]
        temp=[]
        n=len(candidates)
        candidates.sort()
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
            x=i
            while x<n-1 and candidates[x]==candidates[x+1]:
                x+=1
            back(x+1)
            temp.append(candidates[i])
            sumn+=candidates[i]
            back(i+1)
            sumn-=candidates[i]
            temp.pop()
        back(0)
        '''d=dict()
        for i in sol:
            #i.sort()
            i=tuple(i)
            d[i]=1
        sol=[]
        for i in d.keys():
            sol.append(list(i))'''
        return sol
