class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prepos = []
        n = len(nums)

        for i in range(n):
            if i == 0:
                prepos.append(1)
                continue

            prepos.append(prepos[i - 1] * nums[i - 1])

        prev = 1
        for j in range(n - 2, -1, -1):
            prev *= nums[j + 1]

            prepos[j] *= prev
            
        return prepos