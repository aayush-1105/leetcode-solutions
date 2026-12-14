# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        start=1
        end=n
        mid=(end-start)//2
        while start!=mid and end!=mid:
            print(start,mid,end)
            if not(isBadVersion(mid)):
                start=mid
                mid=((end-start)//2)+start
            else:
                end=mid
                mid=((end-start)//2)+start
        print(start,mid,end)
        for i in range(start,end+1):
            if isBadVersion(i):
                return i
