"""
Original problem: https://leetcode.com/problems/time-based-key-value-store
"""

from bisect import bisect_right

class TimeMap:

    def __init__(self):
        self.dic = dict()

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.dic:
            self.dic[key] = [(0, "")]

        self.dic[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.dic:
            return ""
        idx = bisect_right(self.dic[key], (timestamp + 1, "")) - 1
        return self.dic[key][idx][1]
        