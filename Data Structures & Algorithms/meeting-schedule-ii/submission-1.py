"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        arr1 = []
        arr2 = []
        for interval in intervals:
            arr1.append(interval.start)
            arr2.append(interval.end)
        
        arr1.sort()
        arr2.sort()

        ptr1 , ptr2 = 0 , 0 #ptr1 for start , ptr2 for end
        rooms = 0

        while ptr1 < len(intervals):
            if arr1[ptr1] >= arr2[ptr2]:
                rooms -= 1
                ptr2 += 1
            
            rooms += 1
            ptr1 += 1
        
        return rooms