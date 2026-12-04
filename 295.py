"""
Original problem: https://leetcode.com/problems/find-median-from-data-stream
Part of Blind 75
"""


import heapq


class MedianFinder:

    def __init__(self):
        # max heap
        self.smaller = []
        # min heap
        self.bigger = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.bigger, num) 
        # Cannot do while
        # because smaller = [4, 5, 6], bigger = [7, 8, 9]
        # now we add 1 to bigger, this will cause everything in smaller to go into bigger
        if self.smaller and self.bigger and -self.smaller[0] > self.bigger[0]:
            num = - heapq.heappop(self.smaller) 
            heapq.heappush(self.bigger, num)
        
        while len(self.smaller) < len(self.bigger):
            num = heapq.heappop(self.bigger)
            heapq.heappush(self.smaller, -num)

    def findMedian(self) -> float:
        if len(self.smaller) == len(self.bigger):
            return (-self.smaller[0] + self.bigger[0]) / 2
        return -self.smaller[0]
    