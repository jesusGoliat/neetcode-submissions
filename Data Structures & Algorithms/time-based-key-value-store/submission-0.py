from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.storage = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.storage[key].append((timestamp,value))

    def get(self, key: str, timestamp: int) -> str:
        if not key in self.storage or timestamp < self.storage[key][0][0]:
            return ""
        left = 0
        right = len(self.storage[key]) - 1
        while left < right:
            middle = ((left + right) // 2)+1
            val = self.storage[key][middle][0]
            if timestamp < val:
                right = middle - 1
            else:
                left = middle
        
        return self.storage[key][left][1]
        



