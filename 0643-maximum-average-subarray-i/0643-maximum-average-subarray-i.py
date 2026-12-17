class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        curr=sum(nums[:k]) 
        final=curr
        for i in range(k,len(nums)):
            curr=curr+nums[i]-nums[i-k]
            final=max(final,curr)
        return final/float(k)