class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        answer = []
        for i in range(len(nums)):
            if i == 0:
                answer.append(1)
                continue
            
            answer.append(answer[i - 1] * nums[i - 1])

        n = len(nums)
        multiplier = 1
        for j in range(n - 1, -1, -1):
            if j == n - 1:
                continue
            
            multiplier *= nums[j + 1]
            answer[j] = multiplier * answer[j]

        return answer