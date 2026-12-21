class Solution:
    def isValid(self, s: str) -> bool:
        if not s:
            return False
        
        maps = {")":"(", "}":"{", "]":"["}
        stack = []

        for c in s:
            # closing and stack
            if c in maps and stack:
                if stack.pop() != maps[c]:
                    return False
            # opening 
            else:
                stack.append(c)
        
        return not stack
