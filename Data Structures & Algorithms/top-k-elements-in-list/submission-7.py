class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = 0
        freq = {}
        res = ()
        if k == 0: 
            return 0
        for i in range(len(nums)):
            freq[nums[i]] = 1 + freq.get(nums[i], 0)
            
        sorted_freq = sorted(freq.items(), key=lambda item: item[1], reverse = True)
        result = [item[0] for item in sorted_freq[:k]]
        
        return result
        
        

        

            



       


            
