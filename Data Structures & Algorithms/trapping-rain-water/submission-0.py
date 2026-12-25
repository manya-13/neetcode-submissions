class Solution:
    def trap(self, nums: List[int]) -> int:
        
        res = 0
        l, r = 0, len(nums)-1
        lmax, rmax = nums[0], nums[len(nums)-1]
        
        while l < r:
            if lmax < rmax:
                l+=1
                lmax = max(nums[l], lmax)
                res += lmax - nums[l]
            else:
                r-=1
                rmax = max(nums[r], rmax)
                res += rmax - nums[r]
        return res                









        