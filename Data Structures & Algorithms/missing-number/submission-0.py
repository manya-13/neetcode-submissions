class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        list1 = []
        n = len(nums)
        for i in range(0,n+1):
            list1.append(i)
        for i in list1:
            if i not in nums:
                return list1[i]
                
        