class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            search = target - nums[i]
            if search > max(nums):
                pass
            else: 
                for j in range(len(nums)):
                    if i == j:
                        pass
                    else: 
                        if search == nums[j]:
                            return sorted([i, j])