class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hmap = {}
        numlist = []
        for i in range(len(nums)):
            # key:value => nums : count
            if nums[i] not in hmap:
                hmap[nums[i]] = 1 
            else:
                hmap[nums[i]] +=1
        sorted_hmap = sorted(hmap.items(), key=lambda item: item[1],  reverse = True)
        kelements = [key[0] for key in sorted_hmap[:k]]
        return kelements
            


            
