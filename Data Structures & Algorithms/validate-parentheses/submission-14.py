class Solution:
    def isValid(self, s: str) -> bool:

        bracketMap = {"(":")", "[":"]", "{":"}"}
        stack = []

        for c in s:
            if c in bracketMap:
                stack.append(c)
            else:
                if stack:
                    top = stack[-1]
                else:
                    return False

                if c == bracketMap[top]:
                    stack.pop()
                else:
                    return False
        
        return len(stack) == 0


                
        


        