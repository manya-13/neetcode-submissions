class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
      # 1 1 2 8 
      # 48 24 6 1  
      # need to calculate prefix and postfix of the array and multiply them
      # to find the prefix:
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)
        
        res = []
        for i in range(1,len(nums)):
            prefix[i] = prefix[i-1] * nums[i-1]
        print(prefix)
        for j in range(len(nums)-2, -1, -1):
            suffix[j] = suffix[j+1] * nums[j+1]
        print(suffix)
        for k in range(len(nums)):
            res.append(prefix[k]*suffix[k])
        print(res)
        return res


            

        
            