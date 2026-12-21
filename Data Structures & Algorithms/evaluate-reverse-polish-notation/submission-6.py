class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for x in tokens:
            if x == '+':
                stack.append(stack.pop() + stack.pop())

            elif x == '-':
                b = stack.pop()
                a = stack.pop()
                stack.append(a - b)

            elif x == '/':
                b = stack.pop()
                a = stack.pop()
                stack.append(int(a / b))

            elif x == '*':
                stack.append(stack.pop() * stack.pop())

            else:
                stack.append(int(x))

        return stack[-1]