class Solution:
    def isPalindrome(self, x: int) -> bool:

        original = x
        rev_num = 0

        if original < 0:
            return False

        while original > 0:
            remainder = original % 10
            rev_num = (rev_num*10) + remainder
            original //= 10
        
        return rev_num == x