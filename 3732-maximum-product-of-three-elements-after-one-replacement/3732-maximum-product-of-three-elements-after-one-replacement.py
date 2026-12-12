class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        max1=100000*nums[-1]*nums[-2]
        max2=-100000*nums[0]*nums[-1]
        max3=100000*nums[0]*nums[1]
        return max(max1, max2, max3)