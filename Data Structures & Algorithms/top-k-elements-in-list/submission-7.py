class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        has = {}
        halist = [[] for _ in range(len(nums) + 1)]

        for num in nums:
            has[num] = 1 + has.get(num, 0)

        for num in has:
            halist[has[num]].append(num)

        res = []
        for i in range(len(nums), 0, -1):
            if halist[i] == []:
                continue
            for hehe in halist[i]:
                res.append(hehe)
            if len(res) == k:
                return res
            