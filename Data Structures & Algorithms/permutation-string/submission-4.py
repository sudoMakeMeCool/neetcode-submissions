class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        has1 = {}

        for ele in s1:
            has1[ele] = 1 + has1.get(ele, 0)

        window = {}

        l, r = 0, 0
        while r < len(s2):
            window[s2[r]] = 1 + window.get(s2[r], 0)
            if (r - l + 1) < len(s1):
                r += 1
                continue
            
            if has1 == window:
                return True
            else:
                if window[s2[l]] == 1:
                    del window[s2[l]]
                else:
                    window[s2[l]] -= 1
                l += 1
                r += 1
        return False