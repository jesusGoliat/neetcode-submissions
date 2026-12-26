class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        set_hash = set()
        left = 0
        for right,x in enumerate(nums):
            if x in set_hash:
                return True
            set_hash.add(x)
            if right - left >= k:
                set_hash.remove(nums[left])
                left += 1
        return False
            
            
            
