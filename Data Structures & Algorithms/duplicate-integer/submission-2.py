class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        h_set = set()
        for i in range(len(nums)):
            if nums[i] in h_set:
                return True
            else:
                h_set.add(nums[i])
        return False

         