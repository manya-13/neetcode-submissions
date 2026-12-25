class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        res = []
        for i in range(len(nums)):
            d[nums[i]] = d.get(nums[i], 0) + 1
        
        sorted_dict = sorted(d.items(), key= lambda items: items[1], reverse = True)
        for i in range(len(sorted_dict)):
            if i <= k-1:
                res.append(sorted_dict[i][0])
        return res
                

        

        

            



       


            
