class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        pos = 0
        for x in nums:
            if x > nums[pos]:
                pos += 1
                nums[pos] = x
        return pos + 1


