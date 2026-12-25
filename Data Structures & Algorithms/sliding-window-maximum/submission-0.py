class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        max_num = float('-inf')
        res = []
        for i in range(len(nums)-k+1):
            window = nums[i:i+k]
            res.append(max(window))
        return res


        
        

