class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        curr=sum(nums[:k])
        maxs=curr
        for i in range(k,len(nums)):
            curr+=nums[i]-nums[i-k]
            if curr>maxs:
                maxs=curr
        return maxs/float(k)        