class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        if word.islower():
            return True
        if word.isupper():
            return True
        if word[0].islower():
            return False
        for i in range (len(word)):
            if word[i].isupper() and i!=0:
                return False
        return True
        
