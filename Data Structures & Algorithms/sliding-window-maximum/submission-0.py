from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        result = []
        queue = deque()
        left = 0
        for right,val in enumerate(nums):
            while queue and queue[-1][1] <= val:
                queue.pop()
            queue.append((right,val))
            if right - left >= k:
                if queue[0][0] == left:
                    queue.popleft()
                left += 1
            if right - left + 1 == k:
                result.append(queue[0][1])
        return result
