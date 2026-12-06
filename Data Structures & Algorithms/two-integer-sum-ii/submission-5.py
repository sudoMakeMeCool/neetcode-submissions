class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        maxi = numbers[-1]

        for i in range(len(numbers)):
            if numbers[i] + maxi < target:
                continue
            elif numbers[i] + maxi == target:
                return [i + 1, len(numbers)]
            else:
                for j in range(len(numbers)-2, -1, -1):
                    if numbers[i] + numbers[j] == target:
                        return [i+1, j+1]
                    