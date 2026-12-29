class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        has = {}
        longest = 0
        l = 0

        for r in range(len(s)):
            has[s[r]] = 1 + has.get(s[r], 0)

            if (r - l + 1) - max(has.values()) <= k:
                longest = max(longest, r - l + 1)
            else:
                has[s[l]] -= 1
                l += 1
        return longest