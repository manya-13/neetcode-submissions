class Solution:
    def trap(self, height: List[int]) -> int:
        ar=0
        for i in range(1,len(height)-1):
            r=max(height[i+1:len(height)])
            print("right:",r)
            l=max(height[0:i])
            print("left:", l)
             
            t =min(l,r)-height[i]
            if t > 0:
                ar +=t
            
            print("ar:", ar)
        return ar








        