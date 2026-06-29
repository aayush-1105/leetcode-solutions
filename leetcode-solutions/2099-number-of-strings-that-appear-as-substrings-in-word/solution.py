class Solution:
    def numOfStrings(self, patterns: List[str], word: str) -> int:
        '''l=[]
        for i in range (0,len(word)):
            l.append(word[i])'''
        count=0
        for i in patterns:
            if i in word:
                print(i)
                count+=1
            
        return count
