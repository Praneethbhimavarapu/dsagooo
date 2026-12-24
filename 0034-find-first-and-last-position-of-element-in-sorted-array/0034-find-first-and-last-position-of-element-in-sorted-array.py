class Solution(object):
    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        split=-1
        n=len(nums)
        left=0
        right=n-1
        while left<=right:
            mid=left+(right-left)//2
            if nums[mid]==target:
                split=mid
                break
            elif nums[mid]>target:
                right=mid-1
            else:
                left=mid+1
        if split==-1:
           return [-1,-1]
        left=0
        right=split
        while left<=right:
            mid=left+(right-left)//2
            if nums[mid]==target:
                right=mid-1
            else:
                left=mid+1
        first=left
        #right side
        left=split
        right=n-1
        while left<=right:
            mid=left+(right-left)//2
            if nums[mid]==target:
                left=mid+1
            else:
                right=mid-1
        last=right
        return [first,last]

