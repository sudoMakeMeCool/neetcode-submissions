class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mah = {}
        mal = [[] for _ in range(len(nums) + 1)]

        for num in nums:
            mah[num] = 1 + mah.get(num, 0)

        for ele in mah:
            mal[mah[ele]].append(ele)

        result = []
        for i in range(len(mal) - 1, 0, -1):
            for n in mal[i]:
                result.append(n)
                if len(result) == k:
                    return result