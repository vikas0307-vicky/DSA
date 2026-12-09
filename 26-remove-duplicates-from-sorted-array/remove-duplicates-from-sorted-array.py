class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        w = 1
        for i in range(1,n):
            if nums[i] != nums[i-1]:
                nums[w] = nums[i]
                w += 1
        return w