class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        max_length = 0
        for i in range(len(nums)):
            if nums[i] - 1 not in s:
                num = nums[i]
                length = 1
                while num + 1 in s:
                    num = num+1
                    length+=1
                max_length = max(length, max_length)
            else:
                continue

        return max_length

             