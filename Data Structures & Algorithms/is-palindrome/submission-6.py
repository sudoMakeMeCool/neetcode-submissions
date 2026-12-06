class Solution:
    def isPalindrome(self, s: str) -> bool:
        checker = []
        for i in range(len(s)):
            if s[i].isalnum():
                checker.append(s[i].lower())
        print(checker)
        if checker == checker[::-1]:
            return True
        return False
