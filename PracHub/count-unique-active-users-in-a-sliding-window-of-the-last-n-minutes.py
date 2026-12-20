"""
Original problem: https://prachub.com/interview-questions/count-unique-active-users-in-a-sliding-window-of-the-last-n-minutes
"""
# More memory efficient if the same user can send a lot of logs within the window

from collections import OrderedDict

class ActiveUsersTracker:
    def __init__(self, timeWindow):
        self.orderedDict = OrderedDict()
        self.timeWindow = timeWindow

    def addLog(self, userId, timestamp):
        self.orderedDict[userId] = timestamp
        self.orderedDict.move_to_end(userId)

    def activeUsers(self, timestamp: int):
        # A better one version is to check: next(iter(self.orderedDict.values()))
        while self.orderedDict and list(self.orderedDict.values())[0] <= timestamp - self.timeWindow * 60:
            self.orderedDict.popitem(last=False)

        return len(self.orderedDict)


    def getActiveUserIds(self, timestamp: int): 
        while self.orderedDict and list(self.orderedDict.values())[0] <= timestamp - self.timeWindow * 60:
            self.orderedDict.popitem(last=False)

        return sorted(list(self.orderedDict.keys()))


"""
# Memory intensive
from collections import deque

class ActiveUsersTracker:
    def __init__(self, timeWindow):
        self.q = deque([])
        self.timeWindow = timeWindow
        self.cntr = dict()

    def addLog(self, userId, timestamp):
        self.q.append([timestamp, userId])
        self.cntr[userId] = self.cntr.get(userId, 0) + 1

    def activeUsers(self, timestamp: int):
        while self.q and self.q[0][0] <= timestamp - self.timeWindow * 60:
            _, userId = self.q.popleft()
            self.cntr[userId] -= 1
            if self.cntr[userId] == 0:
                del self.cntr[userId]

        return len(self.cntr)


    def getActiveUserIds(self, timestamp: int): 
        while self.q and self.q[0][0] <= timestamp - self.timeWindow * 60:
            _, userId = self.q.popleft()
            self.cntr[userId] -= 1
            if self.cntr[userId] == 0:
                del self.cntr[userId]

        return sorted(list(self.cntr.keys()))
"""