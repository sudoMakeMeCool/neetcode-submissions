class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashbro = {}
        for i in range(len(strs)):
            sorted_str = "".join(sorted(strs[i]))
            if sorted_str in hashbro:
                hashbro[sorted_str].append(strs[i])
            else:
                hashbro[sorted_str] = [strs[i]]

        return list(hashbro.values())