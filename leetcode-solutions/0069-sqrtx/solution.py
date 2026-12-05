class Solution:
    def mySqrt(self, x: int) -> int:
        if x==0:return 0
        start=1
        end=x
        mid=start + (end-start)//2
        while start <= end:
            print(start,mid,end)
            if mid==x//mid:
                return mid
            elif mid>(x//mid):
                end=mid-1
                mid=start+(end-start)//2
            elif mid<(x//mid):
                start=mid+1
                mid=start+(end-start)//2
        return end
