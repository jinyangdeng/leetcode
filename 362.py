"""
Original problem: https://leetcode.com/problems/design-hit-counter
"""

from collections import deque


class HitCounter:

    def __init__(self):
        self.total = 0
        self.q = deque([])

    def hit(self, timestamp: int) -> None:
        self.total += 1
        if len(self.q) == 0 or self.q[-1][0] < timestamp:
            self.q.append([timestamp, 0])
        self.q[-1][1] += 1

    def getHits(self, timestamp: int) -> int:
        # 这个 <= 里的 = 很容易遗漏
        while len(self.q) > 0 and self.q[0][0] <= timestamp - 300:
            _, times = self.q.popleft()
            self.total -= times
        print(self.q)
        return self.total


# Your HitCounter object will be instantiated and called as such:
# obj = HitCounter()
# obj.hit(timestamp)
# param_2 = obj.getHits(timestamp)