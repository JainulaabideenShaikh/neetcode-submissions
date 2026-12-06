class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        res_dict = {}
        for i in nums:
            if i in res_dict.keys():
                return True
            res_dict[i] = 1

        return False

