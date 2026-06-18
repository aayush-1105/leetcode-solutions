class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        s=set()
        for i in nums:
            s.add(i)
        l=list(s)
        lv=[]
        for i in range (0,len(l)):
            lv.append(nums.count(l[i]))
        index=lv.index(max(lv))
        return l[index]
