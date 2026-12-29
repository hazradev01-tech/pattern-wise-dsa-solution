class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        res=[1]*len(nums)
        left=right=1
        for i in range(len(nums)):
            res[i]*=left
            res[-1-i]*=right
            left*=nums[i]
            right*=nums[-1-i]
        return res
        