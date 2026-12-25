class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        nums = nums1 + nums2
        nums = sorted(nums)
        l , r = 0, len(nums)-1
        while l <= r:
            if len(nums)%2 != 0:
                m = (l+r)//2
                return nums[m]
            else: 
                m1, m2 =  (l+r)//2, ((l+r)//2) + 1
                print(nums[m1], nums[m2])
                return (nums[m1] + nums[m2])/2
        return
