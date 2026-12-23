class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        heights.append(0)
        result = 0
        stack = []
        for i in range(len(heights)):
            start_pos = i
            while stack and heights[i] <= stack[-1][0]:
                height,start_pos = stack.pop()
                result = max(result,(i-start_pos)*height)
            stack.append((heights[i],start_pos))
        return result


        