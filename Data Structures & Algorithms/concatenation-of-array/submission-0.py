class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        concat_nums=[]
        for i in range(len(nums)):
            concat_nums.append(nums[i])
        for j in range(len(nums)):
            concat_nums.append(nums[j])
        return concat_nums
