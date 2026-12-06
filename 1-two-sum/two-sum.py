class Solution(object):
    def twoSum(self, a, target):
        n = len(a)
        d={}
        for i in range(n):
            r = target - a[i]
            if r in d:
                return [d[r],i]
            d[a[i]] = i

        # n =len(a)
        # d={}
        # for i in range(n):
        #     r = target - a[i]
        #     if r in d:
        #         return [d[r],i]
        #     d[a[i]]=i