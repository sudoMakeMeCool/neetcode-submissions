class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_clean = [letter for letter in s if letter.isalnum()]
        n = len(s_clean)
        front = 0
        back = n - 1

        while front < back:
            if s_clean[front].lower() != s_clean[back].lower():
                return False
            else:
                front += 1
                back -= 1
        return True