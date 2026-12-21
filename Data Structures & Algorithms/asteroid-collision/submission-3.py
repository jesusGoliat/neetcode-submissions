class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        i = 0
        for x in asteroids:
            while stack and stack[-1] > 0 and x < 0 and stack[-1] < abs(x):
                stack.pop()
            if not stack or x > 0 or stack[-1] < 0:
                stack.append(x)
                continue
            if stack[-1] == abs(x):
                stack.pop()
        return stack
