class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        if nums.count(0)==len(nums):return [[0,0,0]]
        if nums==[]:return nums
        i=0
        l=1
        r=len(nums)-1
        temp=set()
        nums.sort()
        L=[]
        #print(nums)
        while i<len(nums)-2 and l>i:
            while l<len(nums)-1 and r>l:
                #print("Index:   ",i,l,r,"Values:   ",nums[i],nums[l],nums[r],"Sum:   ",nums[i]+nums[l]+nums[r])
                if nums[i]+nums[l]+nums[r]>0:
                    r-=1
                elif nums[i]+nums[l]+nums[r]<0:
                    l+=1
                else:
                    temp.add((nums[i],nums[l],nums[r]))
                    l+=1
                    #r=len(nums)-1
            i+=1
            l=i+1
            r=len(nums)-1
        temp=list(temp)
        for i in temp:
            L.append(list(i))
        return L
            
