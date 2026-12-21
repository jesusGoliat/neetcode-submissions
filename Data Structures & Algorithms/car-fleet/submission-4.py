class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n = len(position)
        time = []
        result = []
        for i in range(n):
            time.append((target - position[i])/speed[i])
        for _,t in sorted(zip(position,time)):
            while result and result[-1] <= t:
                result.pop()
            result.append(t)
        return len(result)

