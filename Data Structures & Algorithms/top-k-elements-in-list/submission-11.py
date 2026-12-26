class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        fre_has = {}
        res = [[] for _ in range(len(nums) + 1)]
        gaga = []

        for i in range(len(nums)):
            fre_has[nums[i]] = 1 + fre_has.get(nums[i], 0)

        for ele in fre_has:   
            res[fre_has[ele]].append(ele)

        for j in range(len(res) - 1, 0, -1):
            for ans in res[j]:
                gaga.append(ans)
                if len(gaga) == k:
                    return gaga
