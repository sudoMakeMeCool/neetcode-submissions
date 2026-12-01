class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        gotcha = {}
        for i in range(len(nums)):
            search = target - nums[i]
            
            if search in gotcha:
                return [gotcha[search], i]
            gotcha[nums[i]] = i