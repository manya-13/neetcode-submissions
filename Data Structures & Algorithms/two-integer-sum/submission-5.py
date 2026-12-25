class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for num in range(len(nums)):
            res = target - nums[num]
            if res in d:
                return [d[res], num]
            d[nums[num]] = num
        return