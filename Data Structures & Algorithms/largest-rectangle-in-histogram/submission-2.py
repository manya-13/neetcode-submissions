class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_rec = 0
        
        for idx,val in enumerate(heights):
            start = idx #update globally
            while stack and stack[-1][1] > val:
                i, h = stack.pop()
                max_rec = max(max_rec, h *(idx-i))
                start = i
            stack.append((start, val))
        for idx, val in stack:
            max_rec = max(max_rec, val*(len(heights)- idx))
    
        return max_rec
            