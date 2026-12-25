class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        twosum_dict = {}
        for i, num in enumerate(nums):
            sol = target - num
            if sol in twosum_dict:
                return [twosum_dict[sol],i] 
            twosum_dict[num] = i 
                 