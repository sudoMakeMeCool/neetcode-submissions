class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        has = {}
        l = 0
        res = 0

        for r in range(len(s)):
            has[s[r]] = has.get(s[r], 0) + 1
            if (r - l + 1) - max(has.values()) <= k:
                res = r - l + 1
            else:
                has[s[l]] -= 1
                l += 1

        return res