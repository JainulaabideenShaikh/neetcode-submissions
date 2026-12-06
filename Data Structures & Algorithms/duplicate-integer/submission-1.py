class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        res_dict = {}
        for i in nums:
            if i in res_dict.keys():
                return True
            res_dict[i] = 1

        return False

