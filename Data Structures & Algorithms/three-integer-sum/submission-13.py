class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        has = set(nums)
        n = len(nums)
        res = []
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                search = -(nums[i] + nums[j])
                sorted_ans = sorted([nums[i], nums[j], search])
                if search in has and sorted_ans not in res and (nums.index(search) != i and nums.index(search) != j):   
                    res.append(sorted_ans)

        return res