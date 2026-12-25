class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) -1
        max_a = float('-inf')
        while l < r:
            b = r - l
            h = min(heights[r], heights[l])
            max_a = max((b*h), max_a)
            if heights[l]< heights[r]:
                l+=1
            else:
                r-=1
        return max_a