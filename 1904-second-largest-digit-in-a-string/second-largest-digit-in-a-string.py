class Solution(object):
    def secondHighest(self, s):
        largest = -1
        second = -1
        unique = set(s)
        for ch in unique:
            if ch.isdigit():
                d = int(ch)
                if d > largest:
                    second = largest
                    largest = d
                    
                elif d > second:
                    second = d
        return second

        