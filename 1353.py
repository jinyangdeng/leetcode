"""
Original problem: https://leetcode.com/problems/maximum-number-of-events-that-can-be-attended
"""

import heapq


class Solution:
    def maxEvents(self, events: list[list[int]]) -> int:
        res = 0
        currTime = 0
        readyToBeAttended = []
        waitingToBeAttended = events

        # for start, end in events:
        #     heapq.heappush(waitingToBeAttended, [start, end])
        heapq.heapify(waitingToBeAttended)
        
        while waitingToBeAttended or readyToBeAttended:
            if len(readyToBeAttended) == 0:
                currTime = waitingToBeAttended[0][0]

            while waitingToBeAttended and waitingToBeAttended[0][0] <= currTime:
                start, end = heapq.heappop(waitingToBeAttended)
                heapq.heappush(readyToBeAttended, end)
            
            mostUrgentEvent = heapq.heappop(readyToBeAttended)
            if mostUrgentEvent >= currTime:
                currTime +=1
                res += 1

        return res

