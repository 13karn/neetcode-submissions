class Solution:
    def isPalindrome(self, s: str) -> bool:
        n=[ch.lower() for ch in s if ch.isalnum()]
        if n == n[::-1]:
            return True
        else:
            return False