class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for i in strs:
            s_list = ''.join(sorted(i))

            res[s_list].append(i)
        
        return list(res.values())




