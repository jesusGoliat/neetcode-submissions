class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        check = {}
        left = 0
        result = 0
        for right in range(len(s)):
            if s[right] in check and check[s[right]] >= left:
                left = check[s[right]] + 1
            check[s[right]] = right
            result = max(result,right - left + 1)
        
        return result


        