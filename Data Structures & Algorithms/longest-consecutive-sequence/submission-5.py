class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        elif len(nums) == 1:
            return 1

        fnl_ctr = 1
        ctr = 1

        sorte = sorted(nums)
        for i in range(len(nums) - 1):
            if (sorte[i] + 1)== sorte[i + 1]:
                ctr += 1
                if ctr > fnl_ctr:
                    fnl_ctr = ctr
            
            elif sorte[i] == sorte[i + 1]:
                continue
            
            else:
                ctr = 1
        
        return fnl_ctr