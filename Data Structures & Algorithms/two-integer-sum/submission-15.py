class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevHash = {}
        for i, n in enumerate(nums):
            search = target - n
            if search in prevHash:
                return [prevHash[search], i]
            prevHash[n] = i
