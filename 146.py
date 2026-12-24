"""
Original problem: https://leetcode.com/problems/lru-cache
"""

from collections import OrderedDict

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.dic = OrderedDict()
        

    def get(self, key: int) -> int:
        if key not in self.dic:
            return -1
        self.dic.move_to_end(key, last=True)
        return self.dic[key]

    def put(self, key: int, value: int) -> None:
        self.dic[key] = value
        self.dic.move_to_end(key, last=True)
        
        if len(self.dic) > self.capacity:
            self.dic.popitem(last=False)
