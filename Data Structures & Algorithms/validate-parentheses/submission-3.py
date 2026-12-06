class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        lib = {"]":"[",")":"(","}":"{"}
        for i in s:
            if i in lib:
                if stack and stack[-1] == lib[i]:
                    stack.pop()
                else:
                    return False
                
            else:
                stack.append(i)
        return True if not stack else False