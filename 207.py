"""
Original problem: https://leetcode.com/problems/course-schedule
Part of Blind 75
"""


from collections import defaultdict, deque


class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        indegree = dict()
        children = defaultdict(list)
        for before, after in prerequisites:
            indegree[after] = indegree.get(after, 0) + 1
            children[before].append(after)
        
        q = deque([])
        for i in range(numCourses):
            if i not in indegree:
                q.append(i)

        while q:
            course = q.popleft()
            for child in children[course]:
                indegree[child] -= 1
                if indegree[child] == 0:
                    q.append(child)
        
        for course in indegree:
            if indegree[course] != 0:
                return False
        return True