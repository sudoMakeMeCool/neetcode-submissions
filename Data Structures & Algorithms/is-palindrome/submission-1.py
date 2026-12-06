class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = [letter for letter in s if letter.isalnum()]
        for i in range(len(s) // 2):
            if s[i].lower() != s[len(s) - 1 - i].lower():
                return False
        return True