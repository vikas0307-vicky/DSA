class Solution(object):
    def removeElement(self, nums, val):
        i = 0 
        for x in nums:
            if x!= val:
                nums[i] = x 
                i = i +1
        return i

        # i = 0
        # for x in nums:
        #     if x!= val:
        #         nums[i]=x
        #         i=i+1
        # return i

        