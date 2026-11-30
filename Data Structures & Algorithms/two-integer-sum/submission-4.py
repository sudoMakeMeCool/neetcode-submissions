class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        for i in range(n):
            for j in range(n):
                if i == j:
                    pass
                else: 
                    if nums[i] + nums[j] == target:
                        return sorted([i,j])