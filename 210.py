"""
Original problem: https://leetcode.com/problems/course-schedule-ii
"""

from collections import defaultdict, deque


class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegree = dict()
        for i in range(numCourses):
            indegree[i] = 0

        child = defaultdict(list)

        for a, b in prerequisites:
            indegree[a] += 1
            child[b].append(a)

        res = []
        q = deque([])
        for course in indegree:
            if indegree[course] == 0:
                q.append(course)

        while q:
            course = q.popleft()
            res.append(course)
            for c in child[course]:
                indegree[c] -= 1
                if indegree[c] == 0:
                    q.append(c)


        return res if len(res) == numCourses else []