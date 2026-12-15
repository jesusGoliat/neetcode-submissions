from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        result = []
        freq = defaultdict(int)
        top_k = [[] for _ in range(n + 1)]

        for x in nums:
            freq[x] += 1

        for key, value in freq.items():
            top_k[value].append(key)

        for elements in reversed(top_k):
            for element in elements:
                result.append(element)
                if len(result) == k:
                    return result