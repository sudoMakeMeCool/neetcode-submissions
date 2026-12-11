class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = []

        for i in range(n):
            front = i + 1
            back = n - 1

            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            search = -(nums[i])
            while front < back:
                if nums[front] + nums[back] == search:
                    res.append([nums[front], -search, nums[back]])
                    front += 1
                    while (nums[front] == nums[front - 1]) and front < back:
                        front += 1
                elif nums[front] + nums[back] < search:
                    front += 1
                else:
                    back -= 1

        return res