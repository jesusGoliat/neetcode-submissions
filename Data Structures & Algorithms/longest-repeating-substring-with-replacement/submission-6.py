from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = defaultdict(int)
        max_freq = 0
        result = 0
        left = 0
        for right in range(len(s)):
            freq[s[right]] += 1
            max_freq = max(max_freq,freq[s[right]])
            if max_freq + k >= right-left+1:
                result = max(result,right-left+1)
            else:
                freq[s[left]] -= 1
                left += 1
        return result

        