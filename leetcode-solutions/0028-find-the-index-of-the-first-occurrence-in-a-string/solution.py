class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if haystack==needle:return 0
        start=0
        end=len(needle)
        while end<=len(haystack):
            print(start,end)
            if haystack[start:end]==needle:
                return start
            else:
                start+=1
                end+=1
        return -1
