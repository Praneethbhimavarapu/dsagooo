class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        maximum=nums[0]
        current_sum=nums[0]
        for i in range(1,len(nums)):
            current_sum = max(nums[i], current_sum + nums[i])
            maximum=max(current_sum,maximum)
        return maximum