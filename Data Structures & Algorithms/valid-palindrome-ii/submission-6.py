class Solution:
    def validPalindrome(self, s: str) -> bool:
        def check(left,right,band):
            if left >= right:
                return True
            if s[left] == s[right]:
                return check(left+1,right-1,band)
            elif band:
                band = False
                return check(left+1,right,band) or check(left,right - 1,band)
            else:
                return False
        return check(0,len(s)-1,True)