class Solution:
    def checkString(self, s: str) -> bool:
        check=False
        for i in s:
            if i =='b':
                check=True
            elif i =='a':
                if check:
                    return False
        return True
        
