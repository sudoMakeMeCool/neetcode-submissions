class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_nums = sorted(nums)
        res = []

        for i in range(len(nums)):
            if sorted_nums[i] > 0:
                break
            if i != 0 and sorted_nums[i] == sorted_nums[i - 1]:
                continue
            front = i + 1
            back = len(nums) - 1

            while front < back:
                if sorted_nums[front] + sorted_nums[back] == -(sorted_nums[i]) and [sorted_nums[i], sorted_nums[front], sorted_nums[back]] not in res:
                    res.append([sorted_nums[i], sorted_nums[front], sorted_nums[back]])
                    front += 1
                    back -= 1
                elif sorted_nums[front] + sorted_nums[back] < -(sorted_nums[i]):
                    front += 1
                else:
                    back -= 1

        return res
