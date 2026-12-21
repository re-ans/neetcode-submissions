class Solution:
    def isValid(self, s: str) -> bool:
        if not s:
            return False
        
        maps = {")":"(", "}":"{", "]":"["}
        stack = []

        for c in s:
            # opening bracket
            if c not in maps:
                stack.append(c)
            # closing bracket
            else:
                if not stack:
                    return False
                opening = stack.pop()
                if opening != maps[c]:
                    return False
        print(stack)
        return False if stack else True