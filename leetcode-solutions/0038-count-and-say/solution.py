class Solution:
    def countAndSay(self, n: int) -> str:
        #Generation
        count=1
        rle='1'
        l=[]
        while count<n:
            i=0
            while i<len(rle):
                cur=rle[i]
                no=0
                while i<len(rle) and rle[i]==cur:
                    no+=1
                    i+=1
                l.append([cur,str(no)])
                if i<len(rle):cur=rle[i]
            rle=''
            for x in l:
                rle+=x[1]+x[0]
            l=[]
            count+=1
        return rle
