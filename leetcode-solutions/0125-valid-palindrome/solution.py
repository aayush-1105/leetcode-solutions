class Solution:
    def isPalindrome(self, s: str) -> bool:
        string=''
        for i in s:
            if i.lower() in 'qwertyuiopasdfghjklzxcvbnmQWERTYUIOPLKJHGFDSAZXCVBNM0123456789':
                string+=i.lower()
        print(string)
        print(string[::-1])
        if string==string[::-1]:
            return True 
        return False
