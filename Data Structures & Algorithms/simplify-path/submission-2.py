class Solution:
    def simplifyPath(self, path: str) -> str:
        path = [x for x in path.split('/') if x]
        stack = []
        for x in path:
            if x == '.':
                continue
            if x == '..':
                if stack:
                    stack.pop()
            else:
                stack.append(x)
        return '/' + '/'.join(stack)
             


        