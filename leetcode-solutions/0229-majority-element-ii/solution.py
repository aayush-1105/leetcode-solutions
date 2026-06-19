class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        if len(nums)==1:
            return [nums[0]]
        if len(nums)==2 :
            if nums[0]!=nums[1]:
                return nums
            else:
                return [nums[0]]
            
        else:
            sol_keys=[]
            sol=[]
            freq={}
            minm=len(nums)//3
            for i in range (0, len(nums)):
                if nums[i] in freq:
                    freq[nums[i]]+=1
                else:
                    freq[nums[i]]=1
            print (freq)
            for k,v in freq.items():
                if v>minm:
                    sol.append(k)
            return (sol)
            print(sol)

            


























'''class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        sol=[]
        if len(nums)==1:
            return [nums[0]]
        if len(nums)==2 :
            if nums[0]!=nums[1]:
                return nums
            else:
                return [nums[0]]
        
        else:
            t=0
            distinct=list(set(nums))
            count=[]
            for i in range (0,len(distinct)):
                count.append(nums.count(distinct[i]))
            count.sort()
            if max(count)>len(nums)/3 and count.index(max(count))=1:
                return [distinct[count.index(count[-1])]]
            elif max(count)>len(nums)/3 and count.index(max(count))>1:
                for i in range (0,)
                return [distinct[count.index(count[-1:-t])]]
            else:
                return []
        '''

