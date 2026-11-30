class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        sol=[]
        for i in nums1:
            if i in nums2:
                if i not in sol:
                    sol.append(i)
                nums2.remove(i)
        return sol
