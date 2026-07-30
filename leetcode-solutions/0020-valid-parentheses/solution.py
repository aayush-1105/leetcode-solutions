class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)==1:
            return False
        stack=[]
        for i in s:
            if i=="(" or i=="{" or i =="[":
                stack.append(i)
            else:
                if len(stack)==0:return False
                top=stack.pop()
                if top=="(" and i!=")":
                    return False
                elif top=="[" and i!="]":
                    return False       
                elif top=="{" and i!="}":
                    return False
        if len(stack)==0:return True
        return False
