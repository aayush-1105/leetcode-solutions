class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        d=dict()
        s=[]
        for i in range (len(nums2)-1,-1,-1):
            print(s,nums2[i])
            if len(s)==0:
                s.append(nums2[i])
                d[nums2[i]]=-1
            elif s[-1]>nums2[i]:
                d[nums2[i]]=s[-1]
                s.append(nums2[i])
            else:
                while len(s)>0 and s[-1]<nums2[i]:
                    s.pop()
                if len(s)>0:
                    d[nums2[i]]=s[-1]
                    s.append(nums2[i])
                else:
                    d[nums2[i]]=-1
                    s.append(nums2[i])
        sol=[]
        
        for i in nums1:
            sol.append(d[i])
        return sol


        
