class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        temp_nums = set(nums)
        if len(temp_nums) == len(nums):
            return False
        return True


         