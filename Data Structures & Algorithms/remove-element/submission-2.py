class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        n = len(nums)
        pos = 0
        for i in range(n):
            if nums[i] != val:
                nums[i],nums[pos] = nums[pos],nums[i]
                pos += 1
        return pos