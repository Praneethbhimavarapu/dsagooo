class Solution(object):
    def findMinArrowShots(self, points):
        """
        :type points: List[List[int]]
        :rtype: int
        """
        points.sort(key=lambda b:b[1])
        last=None
        arrows=0
        for bottom,top in points:
            if bottom>last:
                arrows+=1
                last=top
        return arrows
