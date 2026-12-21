class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0]*len(temperatures)
        stack = []
        for idx,x in enumerate(temperatures):
            while stack and stack[-1][1] < x:
                day,_ = stack.pop()
                result[day] = idx - day
            stack.append((idx,x))
        return result