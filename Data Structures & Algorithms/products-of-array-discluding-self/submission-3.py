class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []

        # prefix loop
        output.append(1)
        for i in range(len(nums) - 1):
            output.append(output[i] * nums[i])

        gay = 1
        for j in range(len(nums) - 1, -1, -1):
            output[j] *= gay
            gay *= nums[j]

        return output