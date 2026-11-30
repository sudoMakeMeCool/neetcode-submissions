class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            search = target - nums[i]
            if search in nums:
                j = nums.index(search)
                if j != i:
                    return sorted([i, j])