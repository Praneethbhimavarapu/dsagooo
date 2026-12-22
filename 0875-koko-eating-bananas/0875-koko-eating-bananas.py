class Solution(object):
    def minEatingSpeed(self, piles, h):
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        left = 1
        right = max(piles)
        while left <= right:
            k = left + (right - left) // 2
            total_hours = 0
            for pile in piles:
                hours = (pile + k - 1) // k
                total_hours += hours
            if total_hours <= h:
                right=k-1     
                pass
            else:
                left=k+1
                pass
        return left