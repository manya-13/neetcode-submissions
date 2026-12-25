class Solution:
    def isValid(self, s: str) -> bool:
        
        d = {
            '}' : '{' , ']': '[', ')' : '('
        }
        stack = []
        for c in s:
            
            if c not in d:
                stack.append(c)
            else:  
                if  stack and stack[-1] == d[c]:
                    stack.pop()
                else:
                    return False
        return not stack 