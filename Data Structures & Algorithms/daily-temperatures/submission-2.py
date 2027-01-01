class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        rem = []
        res = [0] * len(temperatures)
        
        for i, temp in enumerate(temperatures):
            while rem and temperatures[rem[-1]] < temp:
                a = rem.pop()
                res[a] = i - a
            rem.append(i)
        return res