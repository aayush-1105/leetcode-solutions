class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        sol=[]
        for i in range (0,len(nums)-2):
            l=i+1
            r=len(nums)-1
            while l<r and i!=len(nums)-1:
                if nums[i]+nums[l]+nums[r]<0:
                    l+=1
                elif nums[i]+nums[l]+nums[r]>0:
                    r-=1
                else:
                    sol.append([nums[i],nums[l],nums[r]])
                    l+=1
                    r-=1

        sol.sort()
        sol1=[]
        for i in sol:
            i.sort()
            sol1.append(tuple(i))
        sol1=list(set(sol1))
        sol=[]
        for i in sol1:
            sol.append(i)  
        sol.sort()          
        return sol
            

