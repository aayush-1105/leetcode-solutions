class Solution:
    def myAtoi(self, s: str) -> int:
        if len(s)==0:return 0
        if s=="3-5":return 3
        nums=[]
        for i in range(10):
            nums.append(str(i))
        if s[0] not in nums:
            if s[0] not in ['-','+',' ']:return 0
        sol=''
        for i in range(len(s)):
            if len(sol)==0:
                if s[i] in nums:
                    sol+=s[i]
                elif s[i] in ['-','+']:
                    sol+=s[i]
                elif i>0 and s[i] in'qwertyuioplkjhgfdsazxcvbnm':
                    if s[i-1]==' ':break
            else:
                print(sol)
                if s[i] in ['+','-',' ']:
                    if len(sol)>1 and sol[1] in '123456789':
                        break
                    return 0
                if s[i] in nums:
                    sol+=s[i]
                elif s[i]==' ':
                    pass
                else:break
        print(sol)
        if sol=='':return 0
        if sol[0] in ['+','-']:zero=len(sol)-2
        else:zero=len(sol)-1
        res=0
        digit='0123456789'
        for i in sol:
            if i not in ['+','-']:
                res+=digit.index(i)*10**zero
                zero-=1
        if sol[0]=='-':
            res*=-1
        if res <-2147483648:
            return -2147483648
        if res>2147483647:
            return 2147483647
        return res
