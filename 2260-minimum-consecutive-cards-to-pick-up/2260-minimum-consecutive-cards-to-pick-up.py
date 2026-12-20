class Solution(object):
    def minimumCardPickup(self, cards):
        """
        :type cards: List[int]
        :rtype: int
        """
        left = 0
        seen = set()
        ans = len(cards) + 1
        for right in range(len(cards)):
            while cards[right] in seen:
                ans = min(ans, right - left + 1)
                seen.remove(cards[left])
                left += 1
            seen.add(cards[right])
        if ans <= len(cards):
            return ans 
        else:
             return -1
