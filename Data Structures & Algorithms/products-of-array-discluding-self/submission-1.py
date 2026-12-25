class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_arr =  [1] * len(nums)
        postfix_arr = [1] * len(nums)
        res = []
        #prefix_array
        prev = 1
        for i in range(1, len(nums)):
            prev *= nums[i-1]
            prefix_arr[i] = prev
        #postfix_arr
        post = 1
        for i in range(len(nums)-2,-1,-1):
            post *= nums[i+1] 
            postfix_arr[i] = post  
        for i in range(len(nums)):
            res.append(postfix_arr[i]*prefix_arr[i])  
        return res    