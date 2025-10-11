class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        L=nums1+nums2
        L.sort()
        length=len(L)
        if length%2==0:#Even Case
            median1=(len(L))//2
            median2=((len(L))//2)-1
            median=(L[median1]+L[median2])/2
            return median
        else: #Odd Case
            median=(len(L)//2)
            median=L[median]
            return median

        
