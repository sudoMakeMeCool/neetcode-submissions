class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashM = {}
        for i in range(len(nums)):
            search = target - nums[i]
            if search in hashM:
                return [hashM[search], i]
            hashM[nums[i]] = i

        