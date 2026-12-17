class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        l=0
        r=len(height)-1
        best=0
        while l<r:
            h=height[l]if height[l]<height[r]else height[r]
            w=r-l
            area=h*w
            if area > best:
                best=area
            if height[l]<height[r]:
                l+=1
            else:
                r-=1
        return best
        