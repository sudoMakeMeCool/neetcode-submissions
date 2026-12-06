class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        hash_set = set(nums)

        longest = 1
        for num in hash_set:
            ctr = 1
            if num - 1 not in hash_set:
                while ctr + num in hash_set:
                    ctr += 1
            longest = max(longest, ctr)
        return longest