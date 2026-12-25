class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        hmap = {}
        for i, n in enumerate(nums):
            res = target - n
            if res in hmap:
                return [hmap[res], i]
            hmap[n] = i
        
                
            
        