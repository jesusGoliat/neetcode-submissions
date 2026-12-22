from collections import defaultdict
class FreqStack:
    def __init__(self):
        self.freq = defaultdict(int)
        self.stack_freq = []
    def push(self, val: int) -> None:
        self.freq[val] += 1
        index = self.freq[val]
        if index > len(self.stack_freq):
            self.stack_freq.append([val])
        else:
            self.stack_freq[index-1].append(val)
    def pop(self) -> int:
        result = self.stack_freq[-1].pop()
        if not self.stack_freq[-1]:
            self.stack_freq.pop()
        self.freq[result] -= 1
        return result

            
