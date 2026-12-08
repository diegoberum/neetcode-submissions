class Solution:
    def isValid(self, s: str) -> bool:
        
        brackets = {"(": ")", "{": "}", "[": "]"}
        stack = []

        for c in s:
            # if open bracket
            if c in brackets:
                stack.append(c)
            
            # if closing bracket
            elif c not in brackets:
                if stack:# get top of stack
                    top = stack[-1]
                else:
                    return False
                # is 
                if not (brackets[top] == c):
                        return False
                else:
                    stack.pop()
                  
        return len(stack) == 0




        