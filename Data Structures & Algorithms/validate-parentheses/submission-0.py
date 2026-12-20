class Solution:
    def isValid(self, s: str) -> bool:
        valid = {']':'[','}':'{',')':'('}
        stack = []
        for x in s:
            if not x in valid:
                stack.append(x)
            elif stack and stack[-1] == valid[x]:
                stack.pop()
            else:
                return False
        return not stack
