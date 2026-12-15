class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        if num==1:
            return True
        start=1
        end=num
        mid=(end-start)//2
        while end>start :
            print(start,mid,end)
            if start*start==num:
                return True
            elif end*end==num:
                return True
            elif mid*mid>num:
                end=mid-1
                mid=(end-start)//2
                print(start,mid,end)
            elif mid*mid<num:
                start=mid+1
                mid=start+(end-start)//2
                print(start,mid,end)
            else:
                return True
        return False
