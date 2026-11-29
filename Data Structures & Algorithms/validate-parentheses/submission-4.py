class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        parans = {")": "(", "}": "{", "]": "["}

        
        for c in s:
            if c not in parans:
                stack.append(c)
            elif c in parans:
                if not stack:
                    return False
                if stack[-1] != parans[c]:
                    return False
                stack.pop()
        return not stack




        