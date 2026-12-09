class Solution(object):
    def secondHighest(self, s):
        t = set()  # create set to store unique digits
        for i in s:
            if '0'<=i<='9':
                t.add(int(i))  # add digit to the set
        if len(t)>1:
            return sorted(list(t))[-2] #  sort and return second largest one if number of elements are more than 1 
        return -1     # otherwise return -1