class Solution(object):
    def findShortestSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        fr={}
        for i in nums:
            fr[i]=fr.get(i,0)+1
        degree=max(fr.values())
        first = {}
        last = {}
        for i in range(len(nums)):
            if nums[i] not in first:
                first[nums[i]] = i
            last[nums[i]]=i
        ans=len(nums)
        for i in fr:
            if fr[i]==degree:
                ans=min(ans,last[i]-first[i]+1)
        return ans
        
        