class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        strs.sort()
        sol=''
        print(strs)
        for i in range(len(strs[0])):
            print(strs[0][i],strs[-1][i])
            if strs[0][i]==strs[-1][i]:
                sol+=strs[0][i]
            else:break
        return sol


        
