class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        forw = 0
        back = len(numbers)-1

        while forw < back:
            if (numbers[forw] + numbers[back]) == target:
                return [forw + 1, back + 1]
            elif (numbers[forw] + numbers[back]) < target:
                forw += 1
            else:
                back -= 1