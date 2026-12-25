class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = sorted(nums)
        # 2,3,4,4,5,10,20
        count = 1
        maxcount = 1
        if len(nums) ==0:
            return 0
        if len(nums) == 1:
            return len(nums)
        for i in range(len(nums)-1):
            if nums[i+1]-1 == nums[i]:
                start = nums[i]
                count+=1
            elif nums[i+1] == nums[i]:
                continue
            else:
                start = nums[i+1]
                count = 1
            maxcount = max(count, maxcount)
        return maxcount