class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        sol=[]
        nums.sort()
        for i in range (0,len(nums)-2):
            for j in range (i+1,len(nums)-1):
                l=j+1
                r=len(nums)-1
                while l<r:
                    if nums[i]+nums[j]+nums[l]+nums[r]>target:
                        r-=1
                    elif nums[i]+nums[j]+nums[l]+nums[r]<target:
                        l+=1
                    else:
                        sol.append([nums[i],nums[j],nums[l],nums[r]])
                        l+=1
        temp=[]
        for i in sol:
            temp.append(tuple(i))
        sol=list(set(temp))
        return sol

