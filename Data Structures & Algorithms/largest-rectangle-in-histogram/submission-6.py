class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # 7
        # 1
        # 7
        # 2
        # 2 
        # 4
        
        stack = []# store (heights[i], i)
        max_area = 0
        
        for i in range(len(heights)):
            start = i
            while stack and stack[-1][0] > heights[i]:
                h, ind =stack.pop()
                max_area = max(h * (i - ind), max_area)
                start = ind
            stack.append((heights[i], start))
        for j, k in stack:
            max_area = max(max_area, j * (len(heights)-k))
        return max_area    
                