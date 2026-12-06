class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        first_index = 0
        second_index = len(numbers)-1

        while first_index < second_index:
            res = numbers[first_index]+numbers[second_index]
            if res==target:
                return [first_index+1,second_index+1]
            elif res> target:
                second_index -=1
            else:
                first_index += 1