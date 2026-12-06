class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index_dict = {}

        for i, n in enumerate(nums):
            diff = target - n
            if diff in index_dict:
                return [index_dict[diff] , i]
            index_dict[n]=i
