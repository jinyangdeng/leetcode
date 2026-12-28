"""
Original problem: https://leetcode.com/problems/accounts-merge
"""

from itertools import pairwise
from collections import defaultdict

class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        email_to_name = dict()
        for account in accounts:
            name = account[0]
            for email in account[1:]:
                email_to_name[email] = name


        parents = dict()
        rank = dict()
        for account in accounts:
            for email in account[1:]:
                parents[email] = email
                rank[email] = 1

        def find(email): 
            if parents[email] != email:
                parents[email] = find(parents[email])
            return parents[email]

        def union(email1, email2):
            parent1 = find(email1)
            parent2 = find(email2)
            if parent1 == parent2:
                return
            if rank[parent1] >= rank[parent2]:
                parents[parent2] = parent1
                if rank[parent1] == rank[parent2]:
                    rank[parent1] += 1
            else:
                parents[parent1] = parent2

        for account in accounts:
            emails = account[1:]
            for email1, email2 in pairwise(emails):
                union(email1, email2)

        grouping = defaultdict(list)
        for account in email_to_name:
            parentEmail = find(account)
            grouping[parentEmail].append(account)

        res = []
        for group in grouping.values():
            sorted_email = sorted(group)
            name = email_to_name[sorted_email[0]]
            res.append([name] + sorted_email)
        return res

        