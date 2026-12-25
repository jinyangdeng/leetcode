"""
Original problem: https://leetcode.com/problems/task-scheduler
Worth re-doing

The trick is that:
["A","A","A","B","C","D]
After doing the first A, there are 2 A left, but we cannot immediately do another A (cool-down in effect). Instead, we need to do B / C / D / wait
(until cooldown is finished)
"""

import heapq
from collections import Counter, deque


class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        ready = [-times for times in Counter(tasks).values()]
        heapq.heapify(ready)
        cooling = deque([])

        t = 0
        while ready or cooling:
            if len(ready) == 0:
                t = cooling[0][0]
            while cooling and cooling[0][0] <= t:
                heapq.heappush(ready, cooling.popleft()[1])
            times_remaining = heapq.heappop(ready)
            times_remaining += 1
            t += 1
            if times_remaining < 0:
                cooling.append([t + n, times_remaining])
        return t
