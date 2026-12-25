class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        d = {}
        for i in range(len(position)):
            d[position[i]] = speed[i]
        d  = dict(sorted(d.items(), key = lambda x: x[0], reverse= True))
        stack = []
        
        for key, val in d.items():
            stack.append((target - key)/val)
            if len(stack) >=2 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)