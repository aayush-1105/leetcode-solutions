class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        l=s.split(' ')
        l=l[::-1]
        print(l)
        for i in l:
            print(i)
            if i!='':
                return len(i)

        

