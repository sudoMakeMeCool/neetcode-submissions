class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashM = {}
        for i in range(len(nums)):
            if nums[i] in hashM:
                return True
            hashM[nums[i]] = None
        return False