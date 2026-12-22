class Solution:
    def decodeString(self, s: str) -> str:
        count = 0
        stack = []
        prev = []
        for x in s:
            if x.isdigit():
                count = count*10 + int(x)
            elif x == '[':
                stack.append(("".join(prev),count))
                prev = []
                count = 0
            elif x == ']':
                first,k = stack.pop()
                second = k*("".join(prev))
                prev = [first,second]
            else:
                prev.append(x)
        
        return "".join(prev)
        



        