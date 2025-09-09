class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        dictionary = {")" : "(" , "]" : "[" , "}" : "{"}
        
        for char in s:
            if char in dictionary:
                if stack:
                    popped = stack.pop()
                    if popped != dictionary[char]:
                        return False
                else:
                    return False
            else:
                stack.append(char)
        return not stack
